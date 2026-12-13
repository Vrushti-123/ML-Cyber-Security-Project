from networksecurity.exception.exception import NetworkSecurityException
from networksecurity.logging.logger import logging

## configuration of the Data Ingestion Config

from networksecurity.entity.config_entity import DataIngestionConfig
from networksecurity.entity.artifact_entity import DataIngestionArtifact
import os
import sys
import numpy as np
import pandas as pd
import pymongo
from typing import List
from sklearn.model_selection import train_test_split
from dotenv import load_dotenv
load_dotenv()

MONGO_DB_URL=os.getenv("MONGO_DB_URL")


class DataIngestion:
    def __init__(self,data_ingestion_config:DataIngestionConfig):
        try:
            self.data_ingestion_config=data_ingestion_config
        except Exception as e:
            raise NetworkSecurityException(e,sys)
        
    def export_collection_as_dataframe(self):
        # Read data from mongodb

        try:
            database_name=self.data_ingestion_config.database_name
            collection_name=self.data_ingestion_config.collection_name
            self.mongo_client=pymongo.MongoClient(MONGO_DB_URL)
            collection=self.mongo_client[database_name][collection_name]

            df=pd.DataFrame(list(collection.find()))
            if "_id" in df.columns.to_list():
                df=df.drop(columns=["_id"],axis=1)
            # MongoDB automatically adds an _id field to documents.
            # But _id is a MongoDB database identifier, It is not an ML feature.
            # You don't want your model learning from it.
            
            df.replace({"na":np.nan},inplace=True) # later your Data Transformation stage can use an imputer.
            return df
        except Exception as e:
            raise NetworkSecurityException
        
    def export_data_into_feature_store(self,dataframe: pd.DataFrame):
        try:
            feature_store_file_path=self.data_ingestion_config.feature_store_file_path
            #creating folder from the config_entity saved path
            dir_path = os.path.dirname(feature_store_file_path)
            os.makedirs(dir_path,exist_ok=True)
            dataframe.to_csv(feature_store_file_path,index=False,header=True)
            return dataframe
            
        except Exception as e:
            raise NetworkSecurityException(e,sys)
        
    def split_data_as_train_test(self,dataframe: pd.DataFrame):
        try:
            train_set, test_set = train_test_split(
                dataframe, test_size=self.data_ingestion_config.train_test_split_ratio
            )
            logging.info("Performed train test split on the dataframe")

            logging.info(
                "Exited split_data_as_train_test method of Data_Ingestion class"
            )
            
            dir_path = os.path.dirname(self.data_ingestion_config.training_file_path)
            # removes the final file, so path till ingested.
            os.makedirs(dir_path, exist_ok=True)
            
            logging.info(f"Exporting train and test file path.")
            
            train_set.to_csv(
                self.data_ingestion_config.training_file_path, index=False, header=True
            )
            # this converts into csv and then saves them in this path.

            test_set.to_csv(
                self.data_ingestion_config.testing_file_path, index=False, header=True
            )
            logging.info(f"Exported train and test file path.")

            
        except Exception as e:
            raise NetworkSecurityException(e,sys)
        
        
    def initiate_data_ingestion(self):
        # the first constructor automatically does its job when called.
        try:
            # now, this calls/starts the actual reading of data and next steps...
            dataframe=self.export_collection_as_dataframe()
            dataframe=self.export_data_into_feature_store(dataframe)
            self.split_data_as_train_test(dataframe)

            dataingestionartifact=DataIngestionArtifact(trained_file_path=self.data_ingestion_config.training_file_path,
                                                        test_file_path=self.data_ingestion_config.testing_file_path)
            return dataingestionartifact
        # return object with train.csv and test.csv paths.
        # So the artifact is basically a package containing the locations of the outputs produced by Data Ingestion.

        except Exception as e:
            raise NetworkSecurityException


'''
------------------------------CONCEPTS--------------------------------------------
Who actually creates DataIngestionConfig?
This is where pipeline/training_pipeline.py enters.

def start_data_ingestion(self):

Inside it:

self.data_ingestion_config =
    DataIngestionConfig(
        training_pipeline_config=self.training_pipeline_config
    )
So the pipeline creates the configuration.

Then:

data_ingestion = DataIngestion(
    data_ingestion_config=self.data_ingestion_config
    )

Now the actual DataIngestion component gets created.

So the flow is:

TrainingPipeline
       │
       │ creates
       ↓
DataIngestionConfig
       │
       │ passed into
       ↓
DataIngestion


-------------------------------
Feature_store: Why save it? Local copy??

You might ask:
"If I already got the data from MongoDB, why save it again?"

Because now you have a reproducible local artifact.

Suppose MongoDB changes tomorrow.
If you only had:
MongoDB → pipeline
then the exact dataset from today's run could disappear/change.

so, local copy --> you have a record of what was ingested during that pipeline run.

'''