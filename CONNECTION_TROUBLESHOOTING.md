# Connection Hanging - Troubleshooting Guide

If `Databricks: Test Connection` is hanging, try these solutions:

## Quick Fix: Test Connection via Terminal

I've created a test script. Run it to verify your connection works:

```bash
cd /Users/suhaldar/Documents/Professional/SourceCode/Databricks/Databricks-Professional
./test_connection.sh
```

This will test:
1. ✅ If workspace is reachable
2. ✅ If your token is valid
3. ✅ If you can access the API
4. ✅ List available clusters

## If Script Works But Extension Doesn't

### Fix 1: Reload Extension
1. **Command Palette** (Cmd+Shift+P)
2. Type: `Developer: Reload Window`
3. Wait for reload to complete

### Fix 2: Check Extension Output Logs
1. **View** → **Output**
2. Select **"Databricks"** from dropdown
3. Look for error messages
4. Check for timeout or connection errors

### Fix 3: Reinstall Extension
1. Go to **Extensions** (Cmd+Shift+X)
2. Search "Databricks"
3. Click **Uninstall**
4. Restart Cursor
5. Reinstall extension
6. Reload window

### Fix 4: Check Extension Version
The extension might have a bug. Try:
1. Check extension version
2. Update to latest version
3. Or try an older stable version

### Fix 5: Use Databricks CLI Instead
If extension continues to hang, use CLI:

```bash
# Install CLI
pip install databricks-cli

# Configure
databricks configure --token
# Enter your workspace URL and Personal Access Token (from Databricks → User Settings → Access Tokens)

# Test connection
databricks clusters list
```

### Fix 6: Check Network/Firewall
The extension might be blocked:
1. Check if you're behind a corporate firewall
2. Try from a different network
3. Check proxy settings
4. Try disabling VPN temporarily

### Fix 7: Simplify Settings
Try minimal settings (I've already done this):

```json
{
  "databricks.connection": {
    "host": "https://adb-2153241017669703.3.azuredatabricks.net",
    "authType": "personal-access-token",
    "personalAccessToken": "your-token"
  }
}
```

### Fix 8: Check Token Expiration
1. Go to Databricks → **User Settings** → **Access Tokens**
2. Verify token hasn't expired
3. Generate new token if needed
4. Update `settings.json`

## Alternative: Use Databricks Web UI

If extension continues to hang, you can:
1. Use Databricks web UI directly
2. Upload notebooks via web UI
3. Run code there
4. Download results

## Still Hanging?

1. **Cancel the hanging command**: Press `Esc` or close the command palette
2. **Check system resources**: Extension might be stuck
3. **Restart Cursor completely**: Quit and reopen
4. **Check for extension updates**: There might be a bug fix

## Next Steps

1. ✅ Run `./test_connection.sh` to verify connection works
2. ✅ If script works, reload Cursor window
3. ✅ Check extension output logs
4. ✅ Try Databricks CLI as alternative
