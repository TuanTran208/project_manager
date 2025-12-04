import hab
import os
import sys

# Setup HAB_PATHS
dirname = os.path.dirname(os.path.abspath(__file__))
os.environ["HAB_PATHS"] = os.path.join(dirname, "hab_root/site.json")

def verify_conflict():
    print("Verifying Naming Conflict...")
    try:
        resolver = hab.Resolver.instance()
        
        from anytree import RenderTree
        spd2 = resolver.configs.get("SPD2")
        if spd2:
            print("Root: SPD2")
            for pre, fill, node in RenderTree(spd2):
                print(f"{pre}{node.name} ({node.filename})")

        # Try to resolve SPD2's Shot010 Layout (which has all variables)
        uri_spd2 = "SPD2/Seq01/Shot010/Layout"
        cfg_spd2 = resolver.resolve(uri_spd2)
        print(f"Resolved {uri_spd2}: {cfg_spd2.filename}")
        
        # Try to resolve ELM's Shot010
        # Note: We haven't linked it to a sequence, so we try to resolve it directly under ELM if possible,
        # or just check if it exists in the configs.
        
        print(f"\nChecking loaded configs for 'Shot010':")
        # We expect to see if there are multiple or if one overwrote the other
        # Since resolver.configs is a dict, we can't have duplicate keys.
        # Let's see what object is stored at "Shot010" if any.
        
        if "Shot010" in resolver.configs:
            print(f"Found 'Shot010' in configs: {resolver.configs['Shot010'].filename}")
        else:
            print("Did not find 'Shot010' at root of configs.")

        # Check if we can reach the ELM one via context
        # If the name is not unique, we might not be able to distinguish them easily 
        # unless they are children of different nodes.
        
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"Error: {e}")

if __name__ == "__main__":
    verify_conflict()
