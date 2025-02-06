import importlib
import os
import sys
from os.path import dirname, abspath
from dependency_injector import providers, containers
from dependency_injector.wiring import wire

import apollo_common
from apollo_common. service.base_service import BaseService
from apollo common.service.decrypt_service import DecryptServiceGpgImpl
from apollo_common.service.encrypt_service import EncryptServiceGpgImpl
from apollo_common.service.validation enigma_service import ValidateEnigma
from apollo_common.service.secret_service import SecretLockboxServiceImpl
from apollo_common service.remediation_service import ApolloRemediation
from apol LLo. common.s service. remediation service_ Java udf import Apol loRened iat ionJavaUdf
from apollo_common.service.remediation_service_regex import ApolloRemediationRegex
from apollo_common.service.transform_enigma_service import TransformEnigmaBizRaw, TransformEnigmaTxnRaw
from apollo_common.service.transform_gci_service import TransformGciBuyerDetailsRaw, TransformGciMerchantDetailsRaw, TransformGc
from apollo_common.service.transform_zoom_cardability import TransformzoomInfoCardabilityHQ,TransformZoomInfoCardabilityBranch
from apo1o_common.service.transform grayhair. service
from apollo_common.service.transform_zoominfo_service import TransformZoominfoRaw, TransformZoominfoToEverstringHQ, TransformZoor
import TransformGrayhairRaw
from apollo_common.service.spark session_service import SparkSessionService
from apollo_common.service.schema_validation_service import SchemaValidation
from apollo_common.config import default
from apollo_common.constant.common_constants import DEFAULT_ENV, ENV_VARIABLE_KEY


def get_env_config_module():
    env = os.getenv(ENV_VARIABLE_KEY)
    
    if env:
        root_package = name__.split(".")[0]
        config_module = importlib. import_module(f"(root_package).config.(env)")

    return config_module

class ServiceDispatcher:
    """
    This class mainly provides functions to get the right service based on the class type.
    """
    
    def __init__(self, container: containers.Container):
        self.container = container

    def __get_services(self):
        """
        Get a list of service providers. Note: only service that inherits Baseservice class are selected.
        @return:
        """
        return [provider for provider in self.container.traverse(types=[providers.Singleton, providers.Factory]) 
                if issubclass(provider.cls, apollo_comnon.service.base_service.Baseservice)]

    def get-service(self, cs):
        """
        Get the service provider based on the specified class full name.
        @param cls: Full name of the class type
        @return: Service provider object
        """
        services = self.__get_services()
        service = [service for service in services if issubclass(service.cls, cls)][0]

        return service


class Container(containers.DeclarativeContainer):
    """
    A container are collection of providers: configuration provider, service provider, etc.
    It can be used to manage dependency ingestion, configuration management, object wiring, and more
    """

    def __new__(cls, env-None):
        """
        Constructor for the Container class.  It is used to check and load config for the specified environment
        Note due to restriction of DeclarativeContainer, __init__ won't be called
        @param env: Environment
        """
        if env:
            # reset environment variable to specified env
            os.environ [ENV_VARIABLE_KFY] = env
        else:
            #if env is not passed, grab the one from environment variable or use the default value
            env = os.environ.get(ENV_VARIABLE_KEY, DEFAULT_ENV)
    
        # load config for specifc environment if it is NOT local. Local config is loaded from default settings
        if eny != DEFAULT_ENV:
            env_config_module = get_env_config_module()
            cls.config.from_dict(env_config_module.config)
        
        return super(Container, cls).__new__(cls)

    self_ = providers.Self()
    config = providers.Configuration(strict=True)
    
    # load default setting (for local env)
    config.from_dict(default.config)


    secret_service = providers.Singleton(SecretLockboxServiceImpl,
                                         env=config common.env_actual,
                                         lockbox_id=config.lockbox.lockbox_id,
                                         vault_role=config.lockbox, vault_role)

    spark_session_service = providers.Singleton(SparkSessionService,
                                                secret_service=secret_service,
                                                key_app_client_id=config.lackbox.key_apollo_app_client_id,
                                                key_app_client_secret=config.lockbox.key_apollo_app_client_secret,
                                                api_ur =config.dev_exchange.api_url,
                                                api_env=config.common.env_actual)

    decrypt_service = providers.Singleton(DecryptServiceGpgImpl, secret_service=secret_service)
    encrypt_ service = providers.Singleton(EncryptServiceGpgImpl, secret. service-secret_service)
    validation_service_enigma = providers.Singleton(ValidateEnigma)
    remediation_service = providers.Singleton(ApolloRemediation)
    remediation_service_java_udf = providers.Singleton(ApolloRemediationJavaUdf)
    remediation_service_regex = providers.Singleton(ApoLloRemediationRegex)
    enigma_biz_transformation_service = providers.Singleton(TransformEnigmaBizRaw)
    enigma_txn_transformation_service = providers.Singleton(TransformEnigmaTxnRaW)

    gci buyer_transformation_service = providers Singleton(TransformGciBuyerDetailsRaw)
    gci merchant_summary_transformation_ service = providers.Singleton(TransformGciMerchantSummaryRaw)
    gci _mercahnt_details_ transformat ion_service = providers.Singleton(TransformGciMerchantDetailsRaw)

    zoominfo_cardability_hq_transformation_service = providers Singleton(TransformZoomInfoCardabilityHQ)
    zoominfo_cardability_branch_transformation_service = providers.Singleton(TransformZoomInfoCardabilityBranch)

    zi_transformation_service = providers.Singleton(TransformZoominfoRaw)
    zi_es_hq_transformation_service = providers.Singleton(TransformZoominfoToEverstringHQ)
    zi_es_branch_transformation_service = providers.Singleton(TransformZoominfoToEverstringBranch)

    grayhair_transformation_service = providers.Singleton(TransformGrayhairRaw)
    schema_validation_service = providers.Singleton(SchemaValidation)
    dispatcher: ServiceDispatcher = providers.Singleton(Servicepispatcher, __self__)
