import importlib
import os
from pathlib import Path

from dependency_injector import providers, containers

import service.validate_service_gx
from service.base_service import BaseService
from service.ingest_donation2_service import IngestDonation2Service
from service.ingest_donation1_service import IngestDonation1Service
from config import default
from constant.common_constants import DEFAULT_ENV, ENV_VARIABLE_KEY
from service.transform_donation_service import TransformDonataionService
from service.validate_service_gx import ValidateServiceGX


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
            return services_found[0]()
        else:
            return None


class Container(containers.DeclarativeContainer):
    """
    A container is collection of providers: configuration provider, service provider, etc.
    It can be used to manage dependency ingestion, configuration management, object wiring, and more.

    Note, any member or static functions won't be exposed to users, that's why we create a ServiceDispatcher to
    help get service we want based on the class type.
    """

    def __new__(cls, config_path = None):
        """
        Constructor for the Container class.  It is used to check and load config for the specified environment
        Note due to restriction of DeclarativeContainer, __init__ won't be called

        NOTE, Regardless if there is config file passed, if environment variables are setup in the runtime environment, they will be used.

        :param config_path: the path of a configuration file
        """

        # Load configuration and overwrite the default ones. It will create or recreate the service based on the latest config
        if config_path:
            cls.config.from_yaml(config_path)

        cls.create_services()

        return super(Container, cls).__new__(cls)

    __self__ = providers.Self()

    config = providers.Configuration(strict=True)
    
    # load default setting (for local env), settings will be overwritten when Container is constructed based on config path
    config.from_dict(default.app_config)

    dispatcher = providers.Singleton(ServiceDispatcher, __self__)

    @classmethod
    def create_services(cls):
        """
        Creates a list of service. If services are existing, they will be overwritten
        """
        gx_context_root_dir = cls.config.validation_config()
        cls.validation_service = providers.Singleton(ValidateServiceGX, context_root_dir=gx_context_root_dir)

        cls.ingest_donation1_service = providers.Singleton(IngestDonation1Service, validation_service=cls.validation_service)

        cls.ingest_donation2_service = providers.Singleton(IngestDonation2Service, validation_service=cls.validation_service)

        # The Selector chooses which provider to use based on the config
        cls.ingest_service = providers.Selector(
            cls.config.data_source,
            donation_1 = cls.ingest_donation1_service,
            donation_2 = cls.ingest_donation2_service
        )

        cls.transform_service = providers.Singleton(TransformDonataionService, validation_service=cls.validation_service)