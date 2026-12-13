from dataclasses import dataclass

@dataclass
class DataIngestionArtifact:
    trained_file_path:str
    test_file_path:str

@dataclass
class DataValidationArtifact:
    validation_status: bool
    valid_train_file_path: str
    valid_test_file_path: str
    invalid_train_file_path: str
    invalid_test_file_path: str
    drift_report_file_path: str

@dataclass
class DataTransformationArtifact:
    transformed_object_file_path: str
    transformed_train_file_path: str
    transformed_test_file_path: str

@dataclass
class ClassificationMetricArtifact:
    f1_score: float
    precision_score: float
    recall_score: float
    
@dataclass
class ModelTrainerArtifact:
    trained_model_file_path: str
    train_metric_artifact: ClassificationMetricArtifact
    test_metric_artifact: ClassificationMetricArtifact

'''
---------------------------------CONCEPTS-----------------------------------------

@dataclass
class DataIngestionArtifact:

dataclass is used because these classes primarily store data.
------------------------------
Without dataclass:

class DataIngestionArtifact:
    def __init__(self, trained_file_path, test_file_path):
        self.trained_file_path = trained_file_path
        self.test_file_path = test_file_path
------------------------------
With dataclass:

@dataclass
class DataIngestionArtifact:
    trained_file_path: str
    test_file_path: str
------------------------------
Python automatically generates the constructor.
We dont need to write much...
So you can do:

artifact = DataIngestionArtifact(
    trained_file_path="train.csv",
    test_file_path="test.csv"
)

---------------------------------------------------------------------------------------------------
What do they do? They package the output of one pipeline component 
into a structured object so that another component can easily use it.

Config --> fed INTO a module, before it starts working
artifact --> the output of a module after it completes it work


So, class DataIngestionArtifact:
    trained_file_path:str
    test_file_path:str

It is a field that the Data Ingestion component WILL fill with the actual values after it finishes its work.

constant
   ↓
config_entity
   ↓
Data Ingestion component
   ↓
creates files
   ↓
gets their actual paths
   ↓
puts those paths inside DataIngestionArtifact

-----------------------------------
@dataclass
class DataIngestionArtifact:
    trained_file_path: str
    test_file_path: str

These are empty slots waiting to receive information.

Think:
DataIngestionArtifact
┌───────────────────────────────┐
│ trained_file_path = ???       │
│ test_file_path    = ???       │
└───────────────────────────────┘

The Data Ingestion component eventually does something conceptually like:

DataIngestionArtifact(
    trained_file_path=some_actual_train_path,
    test_file_path=some_actual_test_path
)

Here's the exact exaple:
dataingestionartifact=DataIngestionArtifact(
    trained_file_path=self.data_ingestion_config.training_file_path,
    test_file_path=self.data_ingestion_config.testing_file_path
    )
    # these paths came from the config_entity.py 

Then, The object now stores those values. The object now stores those values:

data_ingestion_artifact
        │
        ├── trained_file_path
        │       ↓
        │   ".../train.csv"
        │
        └── test_file_path
                ↓
            ".../test.csv"

Then, The Data Ingestion component's main method will conceptually do:
return data_ingestion_artifact

----------------------------------
Who receives it? The next stage: Data Validation.

data_ingestion_artifact = data_ingestion.initiate_data_ingestion()

Now:
data_ingestion_artifact
        ↓
DataIngestionArtifact object

And it contains:

train.csv path
test.csv path

----------------------------------

data_validation = DataValidation(
    data_ingestion_artifact=data_ingestion_artifact,
    data_validation_config=data_validation_config
)

So Data Validation now has access to the artifact.

Then inside Data Validation, it can do:
data_ingestion_artifact.trained_file_path


So, the same thing goes on for every module. 
artifact_entity simply defines the components that are 
returned by every module and then used by the next one.
'''