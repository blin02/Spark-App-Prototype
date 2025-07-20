import service
import service.ingest_donation_service
import service.ingest_donation_2_service

DATASOURCE_GRAYHAIR = "grayhair"
DATASOURCE_ENIGMA = "enigma_biz"

DATASOURCE_DONATION_1 = "donation_1"
DATASOURCE_DONATION_2 = "donation_2"

DONATION_SERVICE_MAPPER = {
    DATASOURCE_DONATION_1: service.ingest_donation_service.IngestDonationService,
    DATASOURCE_DONATION_2: service.ingest_donation_2_service.IngestDonation2Service
}

# TRANSFORM_SERVICE_MAPPER = {
#     DATASOURCE_GRAYHAIR: service.transform_grayhair_service,
#     DATASOURCE_ENIGMA: service.transform_grayhair_service
# }