import service

DATASOURCE_GRAYHAIR = "grayhair"
DATASOURCE_ENIGMA = "enigma_biz"


TRANSFORM_SERVICE_MAPPER = {
    DATASOURCE_GRAYHAIR: service.transform_grayhair_service,
    DATASOURCE_ENIGMA: service.transform_grayhair_service
}