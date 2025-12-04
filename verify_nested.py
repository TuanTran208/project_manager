import hab
import os
import sys

# Setup HAB_PATHS
dirname = os.path.dirname(os.path.abspath(__file__))
os.environ["HAB_PATHS"] = os.path.join(dirname, "hab_root/site.json")

def verify_nested():
    print("Verifying Nested Configuration...")
    try:
        # Print tree structure
        from anytree import RenderTree
        resolver = hab.Resolver.instance()
        spd2 = resolver.configs.get("SPD2")
        if spd2:
            for pre, fill, node in RenderTree(spd2):
                print(f"{pre}{node.name} ({node.filename})")
        
        uri = "SPD2/Seq02/Shot010"
        cfg = resolver.resolve(uri)
        
        print(f"Successfully resolved {uri}")
        print(f"  Name: {cfg.name}")
        print(f"  Filename: {cfg.filename}")
        print(f"  SHOT_PATH_P4: {cfg.environment.get('SHOT_PATH_P4')}")
        
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"Error resolving nested config: {e}")

if __name__ == "__main__":
    verify_nested()
