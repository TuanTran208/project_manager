import hab
import os
import sys

# Setup HAB_PATHS
dirname = os.path.dirname(os.path.abspath(__file__))
os.environ["HAB_PATHS"] = os.path.join(dirname, "hab_root/site.json")

def test_prototype():
    print("Testing Prototype Config...")
    try:
        resolver = hab.Resolver.instance()
        uri = "project_a/Shot010/Layout"
        cfg = resolver.resolve(uri)
        
        env = cfg.environment
        print(f"Resolved Environment for {uri}:")
        print(f"  SHOT_PATH_P4:    {env.get('SHOT_PATH_P4')}")
        print(f"  SHOT_PATH_LOCAL: {env.get('SHOT_PATH_LOCAL')}")
        
    except Exception as e:
        print(f"Error resolving prototype: {e}")

if __name__ == "__main__":
    test_prototype()
