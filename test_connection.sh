#!/bin/bash
# Test Databricks Connection via REST API
# This script tests if you can connect to Databricks workspace

# Set your workspace URL and token (or use env vars: DATABRICKS_HOST, DATABRICKS_TOKEN)
WORKSPACE_URL="${DATABRICKS_HOST:-https://your-workspace.azuredatabricks.net}"
TOKEN="${DATABRICKS_TOKEN:-YOUR_DATABRICKS_TOKEN}"

echo "Testing Databricks Connection..."
echo "Workspace: $WORKSPACE_URL"
echo ""

# Test 1: Check if workspace is reachable
echo "1. Testing workspace connectivity..."
HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" --max-time 10 -L "$WORKSPACE_URL")
if [ "$HTTP_CODE" == "200" ] || [ "$HTTP_CODE" == "302" ] || [ "$HTTP_CODE" == "303" ] || [ "$HTTP_CODE" == "401" ]; then
    echo "   ✅ Workspace is reachable (HTTP $HTTP_CODE - redirect is normal)"
else
    echo "   ⚠️  Workspace returned HTTP $HTTP_CODE (may still be OK, testing API...)"
fi

# Test 2: Test API authentication
echo ""
echo "2. Testing API authentication..."
API_RESPONSE=$(curl -s -w "\n%{http_code}" --max-time 10 \
    -H "Authorization: Bearer $TOKEN" \
    "$WORKSPACE_URL/api/2.0/clusters/list")

HTTP_CODE=$(echo "$API_RESPONSE" | tail -n1)
RESPONSE_BODY=$(echo "$API_RESPONSE" | sed '$d')

if [ "$HTTP_CODE" == "200" ]; then
    echo "   ✅ Authentication successful!"
    CLUSTER_COUNT=$(echo "$RESPONSE_BODY" | grep -o '"cluster_id"' | wc -l | tr -d ' ')
    echo "   Found $CLUSTER_COUNT cluster(s)"
    echo ""
    echo "   Available clusters:"
    echo "$RESPONSE_BODY" | grep -o '"cluster_name":"[^"]*"' | sed 's/"cluster_name":"/     - /' | sed 's/"$//' || echo "     (No clusters found)"
elif [ "$HTTP_CODE" == "401" ]; then
    echo "   ❌ Authentication failed (401 Unauthorized)"
    echo "   Your token may be expired or invalid"
    echo "   Generate a new token from Databricks → User Settings → Access Tokens"
    exit 1
elif [ "$HTTP_CODE" == "403" ]; then
    echo "   ❌ Access forbidden (403)"
    echo "   Your token may not have sufficient permissions"
    exit 1
elif [ "$HTTP_CODE" == "000" ]; then
    echo "   ❌ Connection timeout"
    echo "   Check your network connection or firewall settings"
    exit 1
else
    echo "   ❌ API call failed (HTTP $HTTP_CODE)"
    echo "   Response: $RESPONSE_BODY"
    exit 1
fi

echo ""
echo "✅ Connection test successful!"
echo ""
echo "If this works but VS Code extension doesn't:"
echo "1. Reload Cursor window (Cmd+Shift+P → 'Developer: Reload Window')"
echo "2. Check extension output logs (View → Output → Databricks)"
echo "3. Try reinstalling the Databricks extension"
