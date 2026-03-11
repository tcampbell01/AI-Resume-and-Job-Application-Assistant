A serverless app where a user:

- uploads a resume

- pastes or uploads a job description

- runs an analysis

gets back:

- fit summary

- matching skills

- missing skills

- suggested resume edits

- a cover letter draft

The AWS backbone will be:

- S3 for files

- API Gateway for endpoints

- Lambda for app logic

- Bedrock for AI analysis

- DynamoDB for state/results

- EventBridge Scheduler for cleanup and reminders
