import os
import sys
import numpy as np
import pandas as pd

"""
defining common constant variable for training pipeline


                    constants/
                        │
                        ▼
               training_pipeline.py
                        │
             ┌──────────┼──────────┐
             ▼          ▼          ▼
       config_entity   components   pipeline
             │          │            │
             ▼          ▼            ▼
       Creates paths  Uses paths   Runs stages


The most important distinction is:
constants/training_pipeline.py --> stores the fixed configuration values.
entity/config_entity.py --> uses those values to construct actual configuration objects and paths.
components/*.py --> actually perform the work using those configurations.

"""

# these following will be used in config_entity.py, or artifact_entity.py,
# rn, we are only defining the structure and the names.
TARGET_COLUMN = "Result"
PIPELINE_NAME: str = "NetworkSecurity"
ARTIFACT_DIR: str = "Artifacts"
FILE_NAME: str = "phisingData.csv" 

TRAIN_FILE_NAME: str = "train.csv"
TEST_FILE_NAME: str = "test.csv"

SCHEMA_FILE_PATH = os.path.join("data_schema", "schema.yaml")

SAVED_MODEL_DIR =os.path.join("saved_models")
MODEL_FILE_NAME = "model.pkl"




"""
Data Ingestion related constant start with DATA_INGESTION VAR NAME
"""

DATA_INGESTION_COLLECTION_NAME: str = "NetworkData"
DATA_INGESTION_DATABASE_NAME: str = "KRISHAI"
DATA_INGESTION_DIR_NAME: str = "data_ingestion"
DATA_INGESTION_FEATURE_STORE_DIR: str = "feature_store"
DATA_INGESTION_INGESTED_DIR: str = "ingested"
DATA_INGESTION_TRAIN_TEST_SPLIT_RATION: float = 0.2

"""
Data Validation related constant start with DATA_VALIDATION VAR NAME
"""
DATA_VALIDATION_DIR_NAME: str = "data_validation"
DATA_VALIDATION_VALID_DIR: str = "validated"
DATA_VALIDATION_INVALID_DIR: str = "invalid"
DATA_VALIDATION_DRIFT_REPORT_DIR: str = "drift_report"
DATA_VALIDATION_DRIFT_REPORT_FILE_NAME: str = "report.yaml"

"""
Data Transformation related constant start with DATA_TRANSFORMATION VAR NAME
"""
# 
DATA_TRANSFORMATION_DIR_NAME: str = "data_transformation"
DATA_TRANSFORMATION_TRANSFORMED_DATA_DIR: str = "transformed"
DATA_TRANSFORMATION_TRANSFORMED_OBJECT_DIR: str = "transformed_object"
PREPROCESSING_OBJECT_FILE_NAME = "preprocessing.pkl"

## kkn imputer to replace nan values
DATA_TRANSFORMATION_IMPUTER_PARAMS: dict = {
    "missing_values": np.nan,
    "n_neighbors": 3,
    "weights": "uniform",
}
DATA_TRANSFORMATION_TRAIN_FILE_PATH: str = "train.npy"
DATA_TRANSFORMATION_TEST_FILE_PATH: str = "test.npy"


"""
Model Trainer ralated constant start with MODE TRAINER VAR NAME
"""

MODEL_TRAINER_DIR_NAME: str = "model_trainer"
MODEL_TRAINER_TRAINED_MODEL_DIR: str = "trained_model"
MODEL_TRAINER_TRAINED_MODEL_NAME: str = "model.pkl"
MODEL_TRAINER_EXPECTED_SCORE: float = 0.6
MODEL_TRAINER_OVER_FIITING_UNDER_FITTING_THRESHOLD: float = 0.05

TRAINING_BUCKET_NAME = "networksecuritybucketvrushti"


''' ---------------------- CONCEPTS ------------------------------ 
1)  TARGET_COLUMN: "Result" --> that's the name of the last column in the dataset ;)

TARGET_COLUMN
       │
       ▼
data_transformation.py
       │
       ├── X = dataframe.drop(TARGET_COLUMN)
       │
       └── y = dataframe[TARGET_COLUMN]


       
2) PIPELINE_NAME: 
    will be used in config_entity.py, or artifact_entity.py
    Just like a constant, so doesnt need to be written again and again.


3) ARTIFACT_DIR

This creates the root directory for the output generated during a pipeline run.
Artifacts/   -->    "Everything produced while processing this particular training run."


4) SCHEMA_FILE_PATH

This tells the validation system: Where is the expected dataset schema?
Will be used inside for DataValidation. 


5) SAVED_MODEL_DIR:

Artifacts/   -->    temporary/intermediate products of a training run
saved_models/     -->       where the trained model is stored for later prediction/deployment.

It points at "final_model" at some point, 
SAVED_MODEL_DIR tells the project where the final trained model should be saved.


--------------------------------------------------------------------------------------
----------------------DATA INGESTION--------------------------------------

Our database has collection_name = "NetworkData", and database_name = "KRISHAI" in MONGODB Atlas :)

Artifacts folder ke andar, basically, Artifacts\09_25_2026_19_44_41\data_ingestion\ingested.
feature_store consists of phisingDAta.csv
ingested consists of test.csv, train.csv

The feature store is basically the local saved copy of the raw data obtained from MongoDB.

Feature_store: 
MongoDB
   ↓
complete dataset


Ingested train/test:
complete dataset
       ↓
train/test split
       ↓
train.csv....test.csv


                    MongoDB
                       │
                       ▼
                   DataFrame
                       │
                       ▼
                 feature_store
                       │
                       ▼
                 train/test split
                    /       \
                   /         \
                  ▼           ▼
              train.csv    test.csv


--------------------------------------------------------------------------------------
----------------------DATA VALIDATION--------------------------------------

Artifacts folder ke andar: Artifacts\09_25_2026_19_44_41\data_validation\drift_report --> report.yaml
Artifacts\09_25_2026_19_44_41\data_validation\validated --> test.csv and train.csv

validated --> This represents data that passed validation.
invalid --> This represents data that failed validation.

drift_report --> The validation component performs a statistical comparison using the 
Kolmogorov-Smirnov test (ks_2samp) in your project. The resulting information is written into the drift report.

-------------
ingested/train.csv & test.csv → raw data that was retrieved/split during Data Ingestion.
validated/train.csv & test.csv → the same data after it has passed the validation checks (schema, columns, data types, etc.).

So yes, the validated files are the versions that the pipeline considers valid and safe to pass to the next stage.
They may contain the same actual data values; the important difference is that the validated versions have successfully passed the validation stage.


--------------------------------------------------------------------------------------
----------------------DATA TRANSFORMATION--------------------------------------

Artifacts\09_25_2026_19_44_41\data_transformation\transformed --> test.npy, train.npy
Artifacts\09_25_2026_19_44_41\data_transformation\transformed_object --> preprocessing.pkl


In your Data Transformation stage:

train.npy → transformed training data in NumPy binary format.
test.npy → transformed testing data in NumPy binary format.
preprocessor.pkl → saved preprocessing object (your ColumnTransformer/pipeline) that remembers how the raw data was transformed.


validated train.csv         validated test.csv
        ↓                           ↓
    preprocessor               preprocessor
        ↓                           ↓
     train.npy                   test.npy


              preprocessor.pkl
                    ↓
            used later to apply
            the SAME transformations
            to new/prediction data

--------------------------------------------------------------------------------------
----------------------MODEL TRAINER--------------------------------------

Artifacts\09_26_2026_19_57_33\model_trainer\trained_model\model.pkl --> 
  
MODEL_TRAINER_EXPECTED_SCORE:
This is a quality threshold. Score should be gretter than this.

MODEL_TRAINER_OVER_FITTING_UNDER_FITTING_THRESHOLD:
This controls how much difference between training and testing performance is tolerated.

TRAINING_BUCKET_NAME = "netwworksecurity"
This is for cloud bucket used for deployment. 

model.pkl --> contains your trained ML model saved as a Python pickle file.


In simple terms:
train.npy
   ↓
Model Trainer
   ↓
trained model
   ↓
model.pkl


Later, during prediction:
new input
   ↓
preprocessor.pkl
   ↓
model.pkl
   ↓
prediction

'''