import hab
import os
import sys
import traceback
import logging
from anytree import RenderTree, AsciiStyle

# Setup Logging
# logging.basicConfig(level=logging.INFO)

# Setup HAB_PATHS
dirname = os.path.dirname(os.path.abspath(__file__))
os.environ["HAB_PATHS"] = os.path.join(dirname, "hab_root/site.json")

try:
    resolver = hab.Resolver.instance()
except Exception as e:
    print(f"Error initializing resolver: {e}")
    sys.exit(1)

def inspect_project(project_name):
    print(f"\nInspecting Project: {project_name}")
    print("=" * 60)

    if project_name in resolver.configs:
        root = resolver.configs[project_name]
        
        # Count stats
        seqs = [c for c in root.children]
        shots = []
        for seq in seqs:
            shots.extend(seq.children)
            
        print(f"Structure: {len(seqs)} Sequences, {len(shots)} Shots")
        print("-" * 60)
        
        # Traverse the tree
        for pre, fill, node in RenderTree(root, style=AsciiStyle()):
            print(f"{pre}{node.name} (Depth: {node.depth})")
            
            if node.depth == 2:
                try:
                    cfg = resolver.resolve(node.uri)
                    
                    # Check distros (requirements)
                    if hasattr(cfg, 'distros') and cfg.distros:
                        print(f"{fill}  Requirements:")
                        for distro in cfg.distros:
                            print(f"{fill}    - {distro}")
                    else:
                        print(f"{fill}  Requirements: None found (checked cfg.distros)")

                    # Check versions (resolved)
                    if hasattr(cfg, 'versions') and cfg.versions:
                        print(f"{fill}  Resolved Versions:")
                        for v in cfg.versions:
                            print(f"{fill}    - {v.name} {v.version}")
                            
                except Exception as e:
                    print(f"{fill}  Error resolving: {e}")
                    # traceback.print_exc() # Disable full traceback to avoid clutter with logging
            elif hasattr(node, 'distros') and node.distros:
                print(f"{fill}  Defined Distros:")
                for distro in node.distros:
                    print(f"{fill}    - {distro}")

    else:
        print(f"Project {project_name} not found in loaded configs.")

inspect_project("SPD2")
inspect_project("ELM")