# IMT Landscapes

## dev
a.k.a Development landscape
API URL: `https://sapit-services-dev-stork-infrastructure-monitoring-app-5937a716.cfapps.eu10-004.hana.ondemand.com/v2/Admin`


## test
a.k.a Test Landscape
API URL: `https://sapit-services-test-penguin-infrastructure-monitoring-a31730fea.cfapps.eu10-004.hana.ondemand.com/v2/Admin`


## prod
a.k.a Production Landscape
API URL: `https://sapit-services-prod-emu-infrastructure-monitoring-app-approuter.cfapps.eu10-004.hana.ondemand.com/v2/Admin`


## Entities available across all three landscapes
"User", "RequestStatus", "RequestType","ApproverStatus","DefaultApprovers","Approver","Role","System","Request","RequestActionLog","SystemLog"


## Sample URL format for Querying data

### To get First 4 Users
GET: https://sapit-services-dev-stork-infrastructure-monitoring-app-5937a716.cfapps.eu10-004.hana.ondemand.com/v2/Admin/User?$top=4&$skip=0

### To next set of 4 Users
GET: https://sapit-services-dev-stork-infrastructure-monitoring-app-5937a716.cfapps.eu10-004.hana.ondemand.com/v2/Admin/User?$top=4&$skip=4