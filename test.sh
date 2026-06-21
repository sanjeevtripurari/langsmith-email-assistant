

# Check Models

 curl -s "https://generativelanguage.googleapis.com/v1beta/models?key=$GOOGLE_API_KEY" | jq -r '.models[].name'

# Check the email

curl -X POST http://localhost:8000/analyze -H "Content-Type: application/json" -d '{
"email":"I paid yesterday but service is not working"
}';echo
{"result":"Here's the analysis of the email:\n\n1.  **sentiment:** Negative\n2.  **category:** Technical Issue / Service Interruption\n3.  **priority:** High\n4.  **professional reply:**\n\nDear Customer,\n\nThank you for reaching out to us.\n\nI understand that you made a payment yesterday and are currently experiencing an issue with your service not working. I sincerely apologize for the inconvenience and frustration this must be causing.\n\nTo help us investigate this promptly and resolve it for you as quickly as possible, could you please provide the following details:\n\n*   The email address or username associated with your account.\n*   The specific service you are having trouble with (if applicable).\n*   Any error messages you might be seeing.\n\nOnce we have this information, our technical team will look into it immediately. We are committed to getting your service back up and running.\n\nThank you for your patience.\n\nSincerely,\n\n[Your Name]\nCustomer Support Team"}
