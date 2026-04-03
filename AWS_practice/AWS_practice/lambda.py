import json, boto3

# Make sure this name matches your DynamoDB table exactly
table = boto3.resource('dynamodb').Table('Students')

def lambda_handler(event, context):
    method = event['requestContext']['http']['method']
    params = event.get('queryStringParameters') or {}
    body = json.loads(event.get('body') or '{}')
    reg = params.get('regNo') or body.get('regNo')

    # CREATE (POST) & UPDATE (PUT) - Both use put_item
    if method == 'POST' or method == 'PUT':
        table.put_item(Item={'regNo': body['regNo'], 'name': body['name']})
        return out(200, f"Success: {method} completed")

    # READ (GET)
    if method == 'GET':
        data = table.get_item(Key={'regNo': reg}).get('Item')
        return out(200, data if data else "Student Not Found")

    # DELETE (DELETE)
    if method == 'DELETE':
        table.delete_item(Key={'regNo': reg})
        return out(200, "Deleted successfully")

def out(status, data):
    return {
        'statusCode': status,
        'body': json.dumps(data),
        'headers': {'Access-Control-Allow-Origin': '*'}
    }
