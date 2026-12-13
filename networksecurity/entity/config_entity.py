'''
all our configuration details will be here
'''

from datetime import datetime
import os
from networksecurity.constant import training_pipeline

print(training_pipeline.PIPELINE_NAME)
print(training_pipeline.ARTIFACT_DIR)

# is folder mein pure mein basically sirf paths create kiye hai....

class TrainingPipelineConfig:
    def __init__(self,timestamp=datetime.now()): #jab call hoga uss wakt ka time le lega
        timestamp=timestamp.strftime("%m_%d_%Y_%H_%M_%S") #converts 09/25/2026 19:44:41 into 09_25_2026_19_44_41
        self.pipeline_name=training_pipeline.PIPELINE_NAME
        self.artifact_name=training_pipeline.ARTIFACT_DIR
        self.artifact_dir=os.path.join(self.artifact_name,timestamp) #Artifacts/09_25_2026_19_44_41
        self.model_dir=os.path.join("final_model")
        self.timestamp: str=timestamp
# TrainingPipelineConfig ek class bana jiske ye sab attributes/objects hai jisko hum 
# TrainingPipelineConfig.pipeline_name etc. karke use kar sakte hai


class DataIngestionConfig:
    def __init__(self,training_pipeline_config:TrainingPipelineConfig):
        self.data_ingestion_dir:str=os.path.join(
            training_pipeline_config.artifact_dir,training_pipeline.DATA_INGESTION_DIR_NAME
            ) # creates Artifacts/09_25_2026_19_44_41/data_ingestion
        self.feature_store_file_path: str = os.path.join(
                self.data_ingestion_dir, training_pipeline.DATA_INGESTION_FEATURE_STORE_DIR, training_pipeline.FILE_NAME
            ) # creates Artifacts/09_25_2026_19_44_41/data_ingestion/phisingData.csv
        self.training_file_path: str = os.path.join(
                self.data_ingestion_dir, training_pipeline.DATA_INGESTION_INGESTED_DIR, training_pipeline.TRAIN_FILE_NAME
            ) # creates Artifacts/09_25_2026_19_44_41/data_ingestion/ingested/train.csv
        self.testing_file_path: str = os.path.join(
                self.data_ingestion_dir, training_pipeline.DATA_INGESTION_INGESTED_DIR, training_pipeline.TEST_FILE_NAME
            )# creates Artifacts/09_25_2026_19_44_41/data_ingestion/ingested/train.csv
        self.train_test_split_ratio: float = training_pipeline.DATA_INGESTION_TRAIN_TEST_SPLIT_RATION
        self.collection_name: str = training_pipeline.DATA_INGESTION_COLLECTION_NAME
        self.database_name: str = training_pipeline.DATA_INGESTION_DATABASE_NAME

class DataValidationConfig:
    def __init__(self,training_pipeline_config:TrainingPipelineConfig):
        self.data_validation_dir: str = os.path.join( training_pipeline_config.artifact_dir, training_pipeline.DATA_VALIDATION_DIR_NAME)
        # creates "data_validation_dir" (so that easier to type, non repititive): training_pipeline_config.artifact_dir + training_pipeline.DATA_VALIDATION_DIR_NAME --> Artifacts/09_25_2026_19_44_41/data_validation
        self.valid_data_dir: str = os.path.join(self.data_validation_dir, training_pipeline.DATA_VALIDATION_VALID_DIR)
        # creates Artifacts/09_25_2026_19_44_41/data_validation/validated 
        self.invalid_data_dir: str = os.path.join(self.data_validation_dir, training_pipeline.DATA_VALIDATION_INVALID_DIR)
        # creates Artifacts/09_25_2026_19_44_41/data_validation/invalid 
        self.valid_train_file_path: str = os.path.join(self.valid_data_dir, training_pipeline.TRAIN_FILE_NAME)
        # creates Artifacts/09_25_2026_19_44_41/data_validation/validated/train.csv
        self.valid_test_file_path: str = os.path.join(self.valid_data_dir, training_pipeline.TEST_FILE_NAME)
        # creates Artifacts/09_25_2026_19_44_41/data_validation/validated/test.csv
        self.invalid_train_file_path: str = os.path.join(self.invalid_data_dir, training_pipeline.TRAIN_FILE_NAME)
        # creates Artifacts/09_25_2026_19_44_41/data_validation/invalid/train.csv
        self.invalid_test_file_path: str = os.path.join(self.invalid_data_dir, training_pipeline.TEST_FILE_NAME)
        # creates Artifacts/09_25_2026_19_44_41/data_validation/invalid/test.csv
        self.drift_report_file_path: str = os.path.join(
            self.data_validation_dir,
            training_pipeline.DATA_VALIDATION_DRIFT_REPORT_DIR,
            training_pipeline.DATA_VALIDATION_DRIFT_REPORT_FILE_NAME,
        ) # creates Artifacts/09_25_2026_19_44_41/data_validation/drift_report/report.yaml


class DataTransformationConfig:
     def __init__(self,training_pipeline_config:TrainingPipelineConfig):
        self.data_transformation_dir: str = os.path.join( training_pipeline_config.artifact_dir,training_pipeline.DATA_TRANSFORMATION_DIR_NAME )
        # for ease of writing: training_pipeline_config.artifact_dir + training_pipeline.DATA_TRANSFORMATION_DIR_NAME --> Artifacts/09_25_2026_19_44_41/data_transformation
        self.transformed_train_file_path: str = os.path.join( self.data_transformation_dir,training_pipeline.DATA_TRANSFORMATION_TRANSFORMED_DATA_DIR,
            training_pipeline.TRAIN_FILE_NAME.replace("csv", "npy"),)
        # creates Artifacts/09_25_2026_19_44_41/data_transformation/transformed_data/train.npy
        self.transformed_test_file_path: str = os.path.join(self.data_transformation_dir,  training_pipeline.DATA_TRANSFORMATION_TRANSFORMED_DATA_DIR,
            training_pipeline.TEST_FILE_NAME.replace("csv", "npy"), )
        # creates Artifacts/09_25_2026_19_44_41/data_transformation/transformed_data/test.npy
        self.transformed_object_file_path: str = os.path.join( self.data_transformation_dir, training_pipeline.DATA_TRANSFORMATION_TRANSFORMED_OBJECT_DIR,
            training_pipeline.PREPROCESSING_OBJECT_FILE_NAME,)
        # creates Artifacts/09_25_2026_19_44_41/data_transformation/transformed_object/preprocessor.pkl
        
class ModelTrainerConfig:
    def __init__(self,training_pipeline_config:TrainingPipelineConfig):
        self.model_trainer_dir: str = os.path.join(
            training_pipeline_config.artifact_dir, training_pipeline.MODEL_TRAINER_DIR_NAME
        )
        # creates Artifacts/09_25_2026_19_44_41/model_trainer
        self.trained_model_file_path: str = os.path.join(
            self.model_trainer_dir, training_pipeline.MODEL_TRAINER_TRAINED_MODEL_DIR, 
            training_pipeline.MODEL_FILE_NAME
        ) # creates Artifacts/09_25_2026_19_44_41/model_trainer/trained_model/model.pkl
        self.expected_accuracy: float = training_pipeline.MODEL_TRAINER_EXPECTED_SCORE
        self.overfitting_underfitting_threshold = training_pipeline.MODEL_TRAINER_OVER_FIITING_UNDER_FITTING_THRESHOLD


'''         CONCEPTS:
config_entity.py takes the fixed values(from constants) and turns them into actual configuration objects.

-------------------------TrainingPipelineConfig----------------------------------
self.artifact_dir = os.path.join(
    self.artifact_name,
    timestamp
)
produces: Artifacts/09_25_2026_19_44_41

TrainingPipelineConfig
│
├── pipeline_name
│      └── NetworkSecurity
│
├── artifact_name
│      └── Artifacts
│
├── artifact_dir
│      └── Artifacts/09_25_2026_19_44_41
│
├── model_dir
│      └── final_model
│
└── timestamp
       └── 09_25_2026_19_44_41

       
Why do we need TrainingPipelineConfig?
Because all the other configuration classes depend on: "training_pipeline_config.artifact_dir"

For example:

DataIngestionConfig(training_pipeline_config) needs to know:

Where should my ingestion files go?
The answer comes from:
"training_pipeline_config.artifact_dir"

which might be:
Artifacts/09_25_2026_19_44_41



-------------------------DataIngestionConfig----------------------------------

'''