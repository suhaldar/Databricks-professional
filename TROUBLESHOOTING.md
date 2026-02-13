# Troubleshooting: "Cannot read properties of null (reading 'getVersionId')"

This error typically occurs when the Databricks extension can't properly connect to your workspace or retrieve cluster information.

## Quick Fixes (Try in Order)

### Fix 1: Reload Cursor/VS Code Window

1. **Command Palette** (Cmd+Shift+P) → `Developer: Reload Window`
2. This refreshes the extension and re-reads settings

### Fix 2: Remove Cluster ID Temporarily

The cluster ID might be invalid or inaccessible. Try removing it:

1. Open `.vscode/settings.json`
2. Remove or comment out the `clusterId` line:
   ```json
   "databricks.connection": {
     "host": "https://adb-2153241017669703.3.azuredatabricks.net",
     "authType": "personal-access-token",
     "personalAccessToken": "your-token",
     // "clusterId": "0213-192952-borscpm6"  // Commented out
   }
   ```
3. Reload window
4. Use `Databricks: Select Cluster` command to select cluster interactively

### Fix 3: Verify Cluster Exists and is Running

1. Go to: https://adb-2153241017669703.3.azuredatabricks.net/
2. Navigate to **Compute** → **Clusters**
3. Verify cluster `0213-192952-borscpm6` exists
4. Ensure it's in **Running** state (not Terminated)
5. If terminated, click **Start** and wait 2-5 minutes

### Fix 4: Reconfigure Connection via Extension

1. **Command Palette** → `Databricks: Configure Connection`
2. Re-enter your workspace URL
3. Re-enter your token
4. This will overwrite settings.json with correct format

### Fix 5: Check Extension Version

1. Go to **Extensions** (Cmd+Shift+X)
2. Search for "Databricks"
3. Check if there's an **Update** button
4. Update to latest version if available
5. Reload window after update

### Fix 6: Clear Extension Cache

1. Close Cursor completely
2. Delete extension cache (if exists):
   ```bash
   rm -rf ~/.cursor/extensions/databricks.databricks-*/
   ```
3. Reinstall extension
4. Reconfigure connection

### Fix 7: Use Alternative Configuration Format

Try using the workspace-level settings instead:

1. Open **Command Palette** → `Preferences: Open User Settings (JSON)`
2. Add connection there instead of workspace settings
3. Or use `.databricks/profiles.json` format

### Fix 8: Check Token Permissions

1. Go to Databricks → **User Settings** → **Access Tokens**
2. Verify your token hasn't expired
3. Check token has proper permissions
4. Generate a new token if needed
5. Update `settings.json` with new token

## Alternative: Use Databricks CLI Instead

If the extension continues to have issues, you can use Databricks CLI:

### Install Databricks CLI

```bash
pip install databricks-cli
```

### Configure CLI

```bash
databricks configure --token
# Enter host: https://adb-2153241017669703.3.azuredatabricks.net
# Enter token: your-token
```

### Run Notebook via CLI

```bash
databricks workspace import test.py /Users/test.py --language PYTHON
databricks runs submit --json-file run.json
```

## Check Extension Output Logs

1. **View** → **Output**
2. Select **"Databricks"** from dropdown
3. Look for detailed error messages
4. Check for connection errors, authentication errors, etc.

## Common Causes

1. **Cluster doesn't exist**: Cluster ID is invalid or cluster was deleted
2. **Cluster terminated**: Cluster needs to be started
3. **Token expired**: Generate new token
4. **Extension version bug**: Update extension
5. **Settings format issue**: Extension can't parse settings.json correctly
6. **Network/firewall**: Can't reach Databricks API

## Still Not Working?

1. Check Databricks extension GitHub issues: https://github.com/databricks/databricks-vscode
2. Try using Databricks web UI directly to verify connection works
3. Consider using Databricks Connect as alternative: https://docs.databricks.com/dev-tools/databricks-connect.html
