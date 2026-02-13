# Azure Databricks Setup Guide for Cursor

This guide will help you configure Cursor (VS Code-based IDE) to run code directly on Azure Databricks clusters.

## Prerequisites

1. **Azure Databricks Workspace** - You need access to an Azure Databricks workspace
2. **Personal Access Token** or **Azure CLI** authentication
3. **Python** installed locally (for local development/testing)

## Step 1: Install Databricks Extension

1. Open Cursor
2. Go to Extensions (Cmd+Shift+X on Mac, Ctrl+Shift+X on Windows/Linux)
3. Search for "Databricks" by Databricks
4. Click **Install**

Alternatively, you can install via command line:

```bash
code --install-extension databricks.databricks
```

## Step 2: Get Your Databricks Workspace URL

1. Log into your Azure Databricks workspace
2. Copy your workspace URL from the browser address bar
   - Format: `https://adb-1234567890123456.7.azuredatabricks.net`
   - Or: `https://your-workspace.cloud.databricks.com`

## Step 3: Create Personal Access Token (Recommended)

### Option A: Personal Access Token (PAT)

1. In Databricks, click your **user icon** (top right) → **User Settings**
2. Go to **Access Tokens** tab
3. Click **Generate New Token**
4. Add a comment (e.g., "Cursor IDE")
5. Set expiration (recommended: 90 days or custom)
6. Click **Generate**
7. **Copy the token immediately** (you won't see it again!)

### Option B: Azure CLI Authentication

If you prefer Azure CLI authentication:

```bash
az login
az account set --subscription "your-subscription-id"
```

## Step 4: Configure Connection in Cursor

### Method 1: Using Command Palette (Recommended)

1. Open Command Palette (Cmd+Shift+P / Ctrl+Shift+P)
2. Type: `Databricks: Configure Connection`
3. Enter your workspace URL
4. Select authentication method:
   - **Personal Access Token**: Paste your token
   - **Azure CLI**: Use your Azure credentials
5. The extension will save your connection settings

### Method 2: Manual Configuration

1. Open `.vscode/settings.json` in your workspace
2. Update the `databricks.connection` section:
   ```json
   "databricks.connection": {
     "host": "https://your-workspace.azuredatabricks.net",
     "authType": "personal-access-token",
     "personalAccessToken": "your-token-here"
   }
   ```

**⚠️ Security Note**: Never commit tokens to git! Add `.vscode/settings.json` to `.gitignore` or use environment variables.

## Step 5: Connect to a Cluster

### Option A: Via Command Palette

1. Command Palette → `Databricks: Select Cluster`
2. Choose your cluster from the list
3. The cluster ID will be saved in your workspace settings

### Option B: Via Settings

Add cluster ID to `.vscode/settings.json`:

```json
"databricks.connection": {
  "clusterId": "your-cluster-id"
}
```

### Option C: Per-Notebook Configuration

You can also specify cluster in notebook metadata:

```json
{
  "metadata": {
    "databricks": {
      "clusterId": "your-cluster-id"
    }
  }
}
```

## Step 6: Create/Open Databricks Notebooks

### Create New Notebook

1. Command Palette → `Databricks: Create Databricks Notebook`
2. Choose language (Python, Scala, SQL, R)
3. The notebook will open with Databricks syntax highlighting

### Open Existing Notebook

- Databricks notebooks are `.py` files with special comments
- The extension recognizes `# Databricks notebook source` header
- Open any `.py` file that starts with this comment

## Step 7: Run Code on Databricks

### Running Cells

1. Open a Databricks notebook (`.py` file)
2. Place cursor in a cell (between `# COMMAND ----------` markers)
3. Press **Cmd+Enter** (Mac) or **Ctrl+Enter** (Windows/Linux)
4. Or click the **Run Cell** button in the editor toolbar

### Running Entire Notebook

- Command Palette → `Databricks: Run All Cells`
- Or use keyboard shortcut: **Cmd+Shift+Enter** / **Ctrl+Shift+Enter**

## Step 8: View Results

- Results appear in the **Output** panel
- Logs and errors are displayed in the **Databricks Output** channel
- You can also view results in the Databricks web UI

## Troubleshooting

### Connection Issues

1. **Verify workspace URL**: Must include `https://` and correct domain
2. **Check token expiration**: Generate a new token if expired
3. **Test connection**: Command Palette → `Databricks: Test Connection`

### Cluster Not Found

1. Ensure cluster is running (not terminated)
2. Verify you have access permissions
3. Check cluster ID is correct

### Code Not Running

1. Ensure cluster is attached (check status bar)
2. Verify Python/Scala version matches cluster
3. Check for syntax errors in notebook cells

### Authentication Errors

- **PAT expired**: Generate a new token
- **Azure CLI**: Run `az login` again
- **Permissions**: Verify your user has workspace access

## Advanced Configuration

### Environment Variables (More Secure)

Instead of storing tokens in settings.json, use environment variables:

1. Create `.env` file (add to `.gitignore`):

   ```
   DATABRICKS_HOST=https://your-workspace.azuredatabricks.net
   DATABRICKS_TOKEN=your-token-here
   ```
2. Update settings.json:

   ```json
   "databricks.connection": {
     "host": "${env:DATABRICKS_HOST}",
     "personalAccessToken": "${env:DATABRICKS_TOKEN}"
   }
   ```

### Multiple Workspaces

You can configure multiple profiles in `.databricks/profiles.json`:

```json
{
  "profiles": [
    {
      "name": "dev",
      "host": "https://dev-workspace.azuredatabricks.net",
      "token": "dev-token"
    },
    {
      "name": "prod",
      "host": "https://prod-workspace.azuredatabricks.net",
      "token": "prod-token"
    }
  ]
}
```

Switch profiles via Command Palette → `Databricks: Select Profile`

## Security Best Practices

1. ✅ **Never commit tokens** to version control
2. ✅ **Use environment variables** for sensitive data
3. ✅ **Set token expiration** dates
4. ✅ **Rotate tokens** regularly
5. ✅ **Use least privilege** access tokens
6. ✅ **Add `.vscode/settings.json`** to `.gitignore` if it contains tokens

## Useful Commands

- `Databricks: Configure Connection` - Set up workspace connection
- `Databricks: Select Cluster` - Choose cluster to use
- `Databricks: Run Cell` - Execute current cell
- `Databricks: Run All Cells` - Execute entire notebook
- `Databricks: Upload Notebook` - Upload notebook to workspace
- `Databricks: Download Notebook` - Download from workspace
- `Databricks: Test Connection` - Verify connection works

## Additional Resources

- [Databricks VS Code Extension Docs](https://docs.databricks.com/dev-tools/vscode-ext.html)
- [Databricks CLI Documentation](https://docs.databricks.com/dev-tools/cli/index.html)
- [Azure Databricks Documentation](https://docs.microsoft.com/azure/databricks/)

## Next Steps

1. ✅ Install Databricks extension
2. ✅ Configure connection with your workspace URL and token
3. ✅ Select a cluster
4. ✅ Create or open a notebook
5. ✅ Start running code on Databricks!

---

**Need Help?** Check the Databricks extension output panel for detailed error messages and logs.
