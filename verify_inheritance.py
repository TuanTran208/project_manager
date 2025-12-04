import hab
import os
import sys

# Setup HAB_PATHS
dirname = os.path.dirname(os.path.abspath(__file__))
os.environ["HAB_PATHS"] = os.path.join(dirname, "hab_root/site.json")

def verify_inheritance():
    print("Verifying Inheritance and Isolation...")
    try:
        resolver = hab.Resolver.instance()
        
        # Check Shot010
        uri1 = "SPD2/Seq01/Shot010"
        cfg1 = resolver.resolve(uri1)
        print(f"  Variables: {getattr(cfg1, 'variables', 'N/A')}")
        path1 = cfg1.environment.get('SHOT_PATH_P4')
        print(f"\n{uri1}:")
        print(f"  SHOT_PATH_P4: {path1}")
        
        # Check Shot020
        uri2 = "SPD2/Seq01/Shot020"
        cfg2 = resolver.resolve(uri2)
        path2 = cfg2.environment.get('SHOT_PATH_P4')
        print(f"\n{uri2}:")
        print(f"  SHOT_PATH_P4: {path2}")
        
        # Verify Isolation
        if path1 != path2:
            print("\nSUCCESS: Paths are distinct.")
        else:
            print("\nFAILURE: Paths are identical.")
            
    except Exception as e:
        print(f"Error resolving: {e}")

if __name__ == "__main__":
    verify_inheritance()
