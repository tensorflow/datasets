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

"""Tests for the bilingual translate TED Talk module."""

from tensorflow_datasets import testing
from tensorflow_datasets.datasets.ted_hrlr_translate import ted_hrlr_translate_dataset_builder


class TedHrlrTranslateTest(testing.DatasetBuilderTestCase):
  DATASET_CLASS = ted_hrlr_translate_dataset_builder.Builder
  BUILDER_CONFIG_NAMES_TO_TEST = ["az_to_en"]
  DL_DOWNLOAD_RESULT = {
      "train": "az_to_en/ted_hrlr-train.parquet",
      "validation": "az_to_en/ted_hrlr-validation.parquet",
      "test": "az_to_en/ted_hrlr-test.parquet",
  }
  SPLITS = {
      "train": 4,
      "validation": 4,
      "test": 4,
  }


class TedHrlrMixedTranslateTest(
    testing.DatasetBuilderTestCase
):
  DATASET_CLASS = ted_hrlr_translate_dataset_builder.Builder

  BUILDER_CONFIG_NAMES_TO_TEST = ["aztr_to_en"]

  DL_DOWNLOAD_RESULT = {
      "train": "aztr_to_en/ted_hrlr-train.parquet",
      "validation": "aztr_to_en/ted_hrlr-validation.parquet",
      "test": "aztr_to_en/ted_hrlr-test.parquet",
  }

  SPLITS = {
      "train": 4,
      "validation": 4,
      "test": 4,
  }


if __name__ == "__main__":
  testing.test_main()
