import json
import os
import hab
import sys

# Setup HAB_PATHS
dirname = os.path.dirname(os.path.abspath(__file__))
os.environ["HAB_PATHS"] = os.path.join(dirname, "hab_root/site.json")

CONFIG_PATH = os.path.join(dirname, "hab_root/configs/SPD2/SPD2_Seq01_Shot010.json")

def update_paths(p4_path, server_path, local_path):
    """Updates the paths in the configuration file."""
    print(f"Updating paths in {CONFIG_PATH}...")
    
    try:
        with open(CONFIG_PATH, 'r') as f:
            data = json.load(f)
        
        # Ensure environment structure exists
        if "environment" not in data:
            data["environment"] = {}
        if "set" not in data["environment"]:
            data["environment"]["set"] = {}
            
        # Update values
        data["environment"]["set"]["SHOT_PATH_P4"] = p4_path
        data["environment"]["set"]["SHOT_PATH_SERVER"] = server_path
        data["environment"]["set"]["SHOT_PATH_LOCAL"] = local_path
        
        with open(CONFIG_PATH, 'w') as f:
            json.dump(data, f, indent=4)
        print(CONFIG_PATH)
        print("Configuration updated successfully.")
        
    except Exception as e:
        print(f"Error updating configuration: {e}")
        sys.exit(1)

def verify_paths():
    """Verifies the paths using hab resolver."""
    print("\nVerifying paths with hab...")
    try:
        resolver = hab.Resolver.instance()
        # Force reload of configs since we modified the file on disk
        # In a real long-running app, we might need to clear cache or re-instantiate
        # For this script, it's a fresh run, but if we ran update then resolve in same process
        # we need to be careful. Here we are just running this script once.
        # However, hab loads configs at startup. If we modify file *after* hab init, 
        # we might need to reload. 
        # Let's initialize resolver *after* update to be safe, or just rely on it reading from disk if it hasn't cached yet.
        # Actually, Resolver.instance() creates it. 
        
        uri = "SPD2/Seq01/Shot010"
        cfg = resolver.resolve(uri)
        
        env = cfg.environment
        print(f"Resolved Environment for {uri}:")
        print(f"  SHOT_PATH_P4:    {env.get('SHOT_PATH_P4')}")
        print(f"  SHOT_PATH_SERVER: {env.get('SHOT_PATH_SERVER')}")
        print(f"  SHOT_PATH_LOCAL:  {env.get('SHOT_PATH_LOCAL')}")
        
    except Exception as e:
        print(f"Error resolving paths: {e}")
        # traceback.print_exc()

if __name__ == "__main__":
    # Example paths
    new_p4 = "//depot/projects/SPD2/Seq01/Shot010/b.ma"
    new_server = "\\\\server\\projects\\SPD2\\Seq01\\Shot010\\a.ma"
    new_local = "D:\\Work\\SPD2\\Seq01\\Shot010\\a.ma"
    
    update_paths(new_p4, new_server, new_local)
    
    # Re-initialize hab to ensure it picks up changes if it was already loaded (it wasn't, but good practice)
    # In this script, we import hab but haven't called instance() yet until verify_paths
    verify_paths()
