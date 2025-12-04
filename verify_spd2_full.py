import hab
import os
import sys

# Setup HAB_PATHS
dirname = os.path.dirname(os.path.abspath(__file__))
os.environ["HAB_PATHS"] = os.path.join(dirname, "hab_root/site.json")

def verify_full():
    print("Verifying Full SPD2 Resolution...")
    try:
        resolver = hab.Resolver.instance()
        
        # Resolve the leaf node (Layout step)
        uri = "SPD2/Seq01/Shot010/Layout"
        cfg = resolver.resolve(uri)
        
        print(f"Successfully resolved {uri}")
        print(f"  Name: {cfg.name}")
        print(f"  Filename: {cfg.filename}")
        
        # Check environment variables
        env = cfg.environment
        print("\nResolved Paths:")
        print(f"  SHOT_PATH_P4:    {env.get('SHOT_PATH_P4')}")
        print(f"  SHOT_PATH_LOCAL: {env.get('SHOT_PATH_LOCAL')}")
        print(f"  SHOT_PATH_SERVER:{env.get('SHOT_PATH_SERVER')}")
        
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"Error: {e}")

if __name__ == "__main__":
    verify_full()
