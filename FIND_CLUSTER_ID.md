# How to Find Your Databricks Cluster ID

## Quick Methods

### Method 1: From Databricks Web UI ⭐ (Easiest)

1. **Log into your workspace**: https://adb-2153241017669703.3.azuredatabricks.net/
2. **Click "Compute"** in the left sidebar (or "Clusters")
3. **Click on your cluster name** (or create one if you don't have any)
4. **Find Cluster ID** in one of these places:
   - **Cluster Details Page**: Look for "Cluster ID" field (format: `1234-567890-abc123`)
   - **URL Bar**: The URL will look like:
     ```
     https://adb-2153241017669703.3.azuredatabricks.net/#setting/clusters/1234-567890-abc123/configuration
     ```
     The cluster ID is the part after `/clusters/` and before `/configuration`

### Method 2: Using Databricks Extension in Cursor ⭐ (Recommended)

1. **Open Command Palette** in Cursor:
   - Mac: **Cmd+Shift+P**
   - Windows/Linux: **Ctrl+Shift+P**
2. **Type**: `Databricks: Select Cluster`
3. **Choose your cluster** from the list
4. The extension will automatically configure it - **no need to copy the ID manually!**

### Method 3: From a Running Notebook

1. Open any notebook in Databricks web UI
2. Look at the **top-right corner** - it shows the attached cluster name
3. **Click the cluster name** → Opens cluster details page
4. Find the **Cluster ID** on that page

### Method 4: Using Databricks CLI

If you have Databricks CLI installed:

```bash
# List all clusters
databricks clusters list

# Get details of a specific cluster (by name)
databricks clusters list --output json | grep -i "your-cluster-name"
```

### Method 5: From Cluster API

You can also use the Databricks REST API:

```bash
curl -X GET \
  https://adb-2153241017669703.3.azuredatabricks.net/api/2.0/clusters/list \
  -H "Authorization: Bearer YOUR_TOKEN" \
  | jq '.clusters[] | {cluster_id: .cluster_id, cluster_name: .cluster_name}'
```

## Cluster ID Format

Cluster IDs typically look like:
- `1234-567890-abc123` (most common)
- `0123-456789-abcde` 
- Sometimes just numbers: `1234567890123456`

## Important Notes

⚠️ **Cluster must be Running**: 
- The cluster needs to be **Running** (not Terminated) to execute code
- You can start/stop clusters from the Compute page

⚠️ **Cluster Access**:
- Make sure you have **permissions** to use the cluster
- Check with your Databricks admin if you can't see any clusters

## Don't Have a Cluster Yet?

### Create a New Cluster:

1. Go to **Compute** → **Create Cluster**
2. Choose:
   - **Cluster Name**: e.g., "My Development Cluster"
   - **Cluster Mode**: **Single Node** (cheaper) or **Standard** (for distributed computing)
   - **Databricks Runtime Version**: Latest LTS version recommended
   - **Node Type**: Choose based on your needs (smaller = cheaper)
3. Click **Create Cluster**
4. Wait for it to start (takes 2-5 minutes)
5. Once running, use **Method 1** or **Method 2** above to get the ID

## Using Cluster ID in Cursor

Once you have the cluster ID, you can:

### Option A: Let Extension Handle It (Easiest)
- Use `Databricks: Select Cluster` command - no manual ID needed!

### Option B: Add to settings.json
```json
"databricks.connection": {
  "host": "https://adb-2153241017669703.3.azuredatabricks.net/",
  "clusterId": "1234-567890-abc123"
}
```

### Option C: Per-Notebook Configuration
Add to notebook metadata (if using JSON notebook format):
```json
{
  "metadata": {
    "databricks": {
      "clusterId": "1234-567890-abc123"
    }
  }
}
```

## Quick Checklist

- [ ] Logged into Databricks workspace
- [ ] Found "Compute" or "Clusters" page
- [ ] Located cluster (or created one)
- [ ] Copied Cluster ID OR used extension to select it
- [ ] Cluster is in "Running" state
- [ ] Configured in Cursor settings or via extension

---

**Tip**: The easiest way is to use the Databricks extension's `Select Cluster` command - it handles everything automatically!
