import service
import service.ingest_donation1_service
import service.ingest_donation2_service

DATASOURCE_DONATION_1 = "donation_1"
DATASOURCE_DONATION_2 = "donation_2"

DONATION_SERVICE_MAPPER = {
    DATASOURCE_DONATION_1: service.ingest_donation1_service.IngestDonation1Service,
    DATASOURCE_DONATION_2: service.ingest_donation2_service.IngestDonation2Service
}
