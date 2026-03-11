Security and cost controls
Security

do not make the bucket public

keep pre-signed upload URLs short-lived

limit Lambda IAM permissions

validate file type and size

avoid logging resume contents in plaintext

Cost control

store extracted text and results so you do not re-run Bedrock unnecessarily

cap resume text length

keep prompt schema tight

clean up old files with Scheduler + TTL

use one analysis pass, not many chained model calls