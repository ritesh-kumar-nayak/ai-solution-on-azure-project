curl --location --request POST 'https://ai-content-safety-1999.cognitiveservices.azure.com/contentsafety/text:analyze?api-version=2024-09-01' \
--header 'Ocp-Apim-Subscription-Key: XXXX' \
--header 'Content-Type: application/json' \
--data-raw '{
  "text": "I harm you",
  "categories": ["Hate", "Sexual", "SelfHarm", "Violence"],
  "haltOnBlocklistHit": true,
  "outputType": "FourSeverityLevels"
}'