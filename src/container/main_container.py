import importlib
import os
from pathlib import Path

from dependency_injector import providers, containers

import service.validate_service_gx
from service.base_service import BaseService
from service.ingest_donation2_service import IngestDonation2Service
from service.ingest_donation1_service import IngestDonation1Service
from config import default
import config
from constant.common_constants import DEFAULT_ENV, ENV_VARIABLE_KEY
from service.transform_donation_service import TransformDonataionService
from service.validate_service_gx import ValidateServiceGX


def get_env_config_module():
    config_module = None
    env = os.getenv(ENV_VARIABLE_KEY)
    
    if env:
        #root_package = __name__.split(".")[0]
        #config_module = importlib.import_module(f"{root_package}.config.{env}")
        config_module = importlib.import_module(f"config.{env}")

    return config_module

class ServiceDispatcher:
    """
    This class mainly provides functions to get the right service based on the class type.
    """
    
    def __init__(self, container: containers.Container):
        self.container = container

    def __get_services(self):
        """
        Get a list of service providers. Note: only service that inherits BaseService class are selected.
        @return: List of service providers
        """
        return [provider for provider in self.container.traverse(types=[providers.Singleton, providers.Factory]) 
                if issubclass(provider.cls, BaseService)]

    def get_service(self, cls):
        """
        Get the service provider based on the specified class full name.
        @param cls: Full name of the class type
        @return: Service provider object
        """
        services = self.__get_services()

        services_found = [service for service in services if issubclass(service.cls, cls)]

        if services_found is not None and len(services_found) > 0:
            return services_found[0]
        else:
            return None


class Container(containers.DeclarativeContainer):
    """
    A container is collection of providers: configuration provider, service provider, etc.
    It can be used to manage dependency ingestion, configuration management, object wiring, and more
    """

    def __new__(cls, config_path=None, env=None):
        """
        Constructor for the Container class.  It is used to check and load config for the specified environment
        Note due to restriction of DeclarativeContainer, __init__ won't be called
        @param env: Environment
        """
        # if env:
        #     # reset environment variable to specified env
        #     os.environ [ENV_VARIABLE_KEY] = env
        # else:
        #     #if env is not passed, grab the one from environment variable or use the default value
        #     env = os.environ.get(ENV_VARIABLE_KEY, DEFAULT_ENV)
        #
        # # load config for specific environment if it is NOT local. Local config is loaded from default settings
        # if env != DEFAULT_ENV:
        #     env_config_module = get_env_config_module()
        #     cls.config.from_dict(env_config_module.config)

        if config_path:
            cls.config.from_yaml(config_path)

        validation_service = cls.dispatcher().get_service(service.validate_service_gx.ValidateBaseService)

        if validation_service is None:
            gx_context_root_dir = f"{Path(__file__).parent.parent.absolute()}/great_expectations"
            cls.validation_service = providers.Singleton(ValidateServiceGX, context_root_dir=gx_context_root_dir)

            cls.ingest_donation1_service = providers.Singleton(IngestDonation1Service, validation_service=cls.validation_service)

            cls.ingest_donation2_service = providers.Singleton(IngestDonation2Service)

            cls.transform_service = providers.Singleton(TransformDonataionService, validation_service=cls.validation_service)

        return super(Container, cls).__new__(cls)

    __self__ = providers.Self()

    config = providers.Configuration(strict=True)
    
    # load default setting (for local env), settings will be overwritten when Container is constructed based on config path
    config.from_dict(default.config)

    # ingest_donation_service = providers.Singleton(IngestDonationService, secret_service=secret_service)

    dispatcher = providers.Singleton(ServiceDispatcher, __self__)
