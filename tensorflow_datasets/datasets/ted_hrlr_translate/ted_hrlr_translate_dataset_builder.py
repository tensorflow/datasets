# coding=utf-8
# Copyright 2026 The TensorFlow Datasets Authors.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""TED talk high/low-resource paired language data set from Qi, et al. 2018."""

import pyarrow.parquet as pq

import tensorflow_datasets.public_api as tfds

_DATA_URL = (
    "https://huggingface.co/datasets/neulab/ted_hrlr/resolve/"
    "8cd7c609343936a17e42248431a3fd35275b80f5"
)

_VALID_LANGUAGE_PAIRS = (
    ("az", "en"),
    ("az_tr", "en"),
    ("be", "en"),
    ("be_ru", "en"),
    ("es", "pt"),
    ("fr", "pt"),
    ("gl", "en"),
    ("gl_pt", "en"),
    ("he", "pt"),
    ("it", "pt"),
    ("pt", "en"),
    ("ru", "en"),
    ("ru", "pt"),
    ("tr", "en"),
)


class TedHrlrConfig(tfds.core.BuilderConfig):
  """BuilderConfig for TED talk data comparing high/low resource languages."""

  def __init__(self, *, language_pair=(None, None), **kwargs):
    """BuilderConfig for TED talk data comparing high/low resource languages.

    The first language in `language_pair` should either be a 2-letter coded
    string or two such strings joined by an underscore (e.g., "az" or "az_tr").
    In cases where it contains two languages, the train data set will contain an
    (unlabelled) mix of the two languages and the validation and test sets
    will contain only the first language. This dataset will refer to the
    source language by the 5-letter string with the underscore. The second
    language in `language_pair` must be a 2-letter coded string.

    For example, to get pairings between Russian and English, specify
    `("ru", "en")` as `language_pair`. To get a mix of Belarusian and Russian in
    the training set and purely Belarusian in the validation and test sets,
    specify `("be_ru", "en")`.

    Args:
      language_pair: pair of languages that will be used for translation. The
        first will be used as source and second as target in supervised mode.
      **kwargs: keyword arguments forwarded to super.
    """
    name = "%s_to_%s" % (language_pair[0].replace("_", ""), language_pair[1])  # pyrefly: ignore[missing-attribute]

    description = "Translation dataset from %s to %s in plain text." % (
        language_pair[0],
        language_pair[1],
    )
    super(TedHrlrConfig, self).__init__(
        name=name, description=description, **kwargs
    )

    # Validate language pair.
    assert language_pair in _VALID_LANGUAGE_PAIRS, (
        "Config language pair (%s, %s) not supported" % language_pair
    )

    self.language_pair = language_pair


class Builder(tfds.core.GeneratorBasedBuilder):
  """TED talk data set for comparing high and low resource languages."""

  BUILDER_CONFIGS = [
      TedHrlrConfig(  # pylint: disable=g-complex-comprehension
          language_pair=pair,
          version=tfds.core.Version("1.0.0"),
          release_notes={
              "1.0.0": "New split API (https://tensorflow.org/datasets/splits)",
          },
      )
      for pair in _VALID_LANGUAGE_PAIRS
  ]

  def _info(self):
    return self.dataset_info_from_configs(
        features=tfds.features.Translation(
            languages=self.builder_config.language_pair  # pyrefly: ignore[missing-attribute]
        ),
        homepage="https://github.com/neulab/word-embeddings-for-nmt",
        supervised_keys=self.builder_config.language_pair,  # pyrefly: ignore[missing-attribute]
    )

  def _split_generators(self, dl_manager):
    """Downloads the Parquet files for the selected configuration."""
    config = self.builder_config.name

    urls = {
        split: f"{_DATA_URL}/{config}/ted_hrlr-{split}.parquet"
        for split in ("train", "validation", "test")
    }

    paths = dl_manager.download(urls)

    return {
        split: self._generate_examples(path)
        for split, path in paths.items()
    }

  def _generate_examples(self, file_path):
    """Generates non-empty translation pairs."""
    source, target = self.builder_config.language_pair
    parquet_file = pq.ParquetFile(str(file_path))
    idx = 0

    for batch in parquet_file.iter_batches(
        columns=["translation"]
    ):
      for translation in batch.column(0).to_pylist():
        result = {
            source: translation[source],
            target: translation[target],
        }

        if all(result.values()):
          yield idx, result

        idx += 1
