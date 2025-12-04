# Project Setup Walkthrough

I have successfully set up the **SPD2** and **ELM** projects using `hab`. This involved creating the project structure, configuration files, and necessary software distributions.

## Project Structure

The project structure is organized as follows:

```
project_manager/
├── hab_root/
│   ├── configs/
│   │   ├── SPD2/
│   │   │   ├── SPD2.json
│   │   │   ├── SPD2_Seq01.json
│   │   │   └── ...
│   │   └── ELM/
│   │       ├── ELM.json
│   │       ├── ELM_C01.Seq01.Act1.json
│   │       └── ...
│   ├── distros/
│   │   ├── maya/
│   │   ├── Prism/
│   │   ├── PySide2/
│   │   ├── PySide6/
│   │   └── openimageio/
│   └── site.json
└── test.py
```

## Configuration Details

### SPD2 Project
- **Distributions**: Maya 2025, Prism 1.0.0, PySide6 1.0.0, OpenImageIO 3.11
- **Structure**: 2 Sequences, 5 Shots
- **Resolution**: All shots correctly inherit and resolve their dependencies.

### ELM Project
- **Distributions**: Maya 2023, Prism 1.0.0, PySide2 1.0.0, OpenImageIO 3.9
- **Structure**: 2 Sequences, 5 Shots
- **Resolution**: All shots correctly inherit and resolve their dependencies.

## Key Fixes Implemented

1.  **Site Configuration**: Updated `site.json` to correctly locate configuration files using `configs/*` and relying on `hab`'s directory scanning.
2.  **Distro Naming**: Corrected the `name` field in `Prism`, `PySide2`, and `PySide6` configurations to match the package name (e.g., "Prism") instead of the version ("1.0.0"). This resolved "already set" warnings and resolution errors.
3.  **JSON Syntax**: Fixed trailing commas in SPD2 configuration files to ensure valid JSON.
4.  **Inheritance**: Removed empty `"distros": []` entries from sub-configurations to allow correct inheritance of distributions from the project root.
5.  **Version Standards**: Renamed `default` version directories to `1.0.0` to comply with PEP 440 versioning standards required by `hab`.

## Verification

I created and ran a `test.py` script to verify the setup. The script traverses the project structure and resolves the configuration for each shot, listing the effective software distributions and their resolved versions.

**Example Output (ELM):**
```
+-- C01.Seq01.Act1 (Depth: 1)
    |-- Shot010 (Depth: 2)
    |     Requirements:
    |       - maya
    |       - Prism
    |       - PySide2
    |       - openimageio
    |     Resolved Versions:
    |       - maya==2023 2023
    |       - Prism==1.0.0 1.0.0
    |       - PySide2==1.0.0 1.0.0
    |       - openimageio==3.9 3.9
```

```

## Path Support for Shot010

I have added support for defining P4, Server, and Local paths in the `SPD2_Seq01_Shot010.json` configuration.

### Configuration Update
The `SPD2_Seq01_Shot010.json` file now includes an `environment` section:
```json
"environment": {
    "set": {
        "SHOT_PATH_P4": "placeholder_p4",
        "SHOT_PATH_SERVER": "placeholder_server",
        "SHOT_PATH_LOCAL": "placeholder_local"
    }
}
```

### Modification Script
A Python script `modify_paths.py` has been created to programmatically update these paths.

**Usage:**
```bash
uv run .\modify_paths.py
```

**Functionality:**
1.  Loads `SPD2_Seq01_Shot010.json`.
2.  Updates `SHOT_PATH_P4`, `SHOT_PATH_SERVER`, and `SHOT_PATH_LOCAL` with new values.
3.  Saves the configuration file.
4.  Uses `hab` to resolve the configuration and verify the updated values.

**Verification Output:**
```
Resolved Environment for SPD2/Seq01/Shot010:
  SHOT_PATH_P4:    ['//depot/projects/SPD2/Seq01/Shot010']
  SHOT_PATH_SERVER: ['//server/projects/SPD2/Seq01/Shot010']
  SHOT_PATH_LOCAL:  ['D:/Work/SPD2/Seq01/Shot010']
```

```

## Advanced Configuration Patterns

I have researched and prototyped solutions for your advanced requirements: dynamic paths, step/category structures, and conditional versioning.

### 1. Dynamic Paths (Variables)
Instead of hardcoding paths, you can define variables in your configuration and use them to construct paths dynamically.

**Example Config:**
```json
"variables": {
    "project": "SPD2",
    "shot": "Shot010",
    "filename": "shot.ma"
},
"environment": {
    "set": {
        "SHOT_PATH": "//depot/projects/{project}/{shot}/{filename}"
    }
}
```

### 2. Steps and Categories
You can model Steps (e.g., Layout, Anim) and Categories (e.g., Previz, Blockout) as nested configurations.
- `SPD2_Seq01_Shot010.json` (Shot Level)
  - `SPD2_Seq01_Shot010_Layout.json` (Step Level - Inherits from Shot)

**Example Step Config (`..._Layout.json`):**
```json
{
    "name": "Layout",
    "inherits": true,
    "variables": {
        "step": "Layout",
        "category": "Previz"
    },
    ...
}
```

### 3. Conditional Versioning (P4 vs Local)
To handle different naming conventions (e.g., versioned files locally but unversioned on P4), you can define separate path templates using variables.

**Example:**
```json
"variables": {
    "version": "v001",
    "filename_p4": "shot.ma",
    "filename_local": "shot_{version}.ma"
},
"environment": {
    "set": {
        "SHOT_PATH_P4": ".../{filename_p4}",      // Resolves to .../shot.ma
        "SHOT_PATH_LOCAL": ".../shot_{version}.ma" // Resolves to .../shot_v001.ma
    }
}
```

```

### 4. Inheritance and Optimization
To avoid repeating environment definitions for every shot, you can define the path patterns at a higher level (e.g., Sequence) and inherit them.

**Sequence Config (`SPD2_Seq01.json`):**
Defines the pattern using variables.
```json
"environment": {
    "set": {
        "SHOT_PATH_P4": "//depot/projects/{project}/{seq}/{shot}/a.ma"
    }
}
```

**Shot Config (`SPD2_Seq01_Shot010.json`):**
Inherits the pattern and provides the specific variable values.
```json
"inherits": true,
"variables": {
    "project": "SPD2",
    "seq": "Seq01",
    "shot": "Shot010"
}
```

**Result:**
- `Shot010` resolves to `.../Shot010/a.ma`
- `Shot020` resolves to `.../Shot020/a.ma`

```

### 5. Nested Folder Structure
You can organize your configuration files into nested folders (e.g., per Shot, Step, Category) instead of a flat list.

**Setup:**
Updated `site.json` to support recursive discovery:
```json
"config_paths": [
  "{relative_root}/configs/*",
  "{relative_root}/configs/**"  // Enables recursive search
]
```

**Example Structure:**
```
configs/
  SPD2/
    Seq02/
      Shot010/
        Shot010.json
```

**Verification:**
```

### 6. SPD2 Consolidation & Advanced Variables
I consolidated the `SPD2` project into a nested structure and implemented advanced path resolution.

**Structure:**
```
configs/SPD2/
  Seq01/
    Shot010/
      Shot010.json
      Layout/
        Layout.json
```

**Resolution Logic:**
1.  **Sequence (`Seq01.json`)**: Defines the master path templates.
    ```json
    "SHOT_PATH_P4": ".../{project}/{seq}/{shot}/{step}/{category}/{filename_p4}"
    ```
2.  **Shot (`Shot010.json`)**: Defines context variables (`project`, `seq`, `shot`).
3.  **Step (`Layout.json`)**: Inherits from Shot, defines step-specific variables (`step`, `category`, `version`, `filename_p4`).

**Result:**
Resolving `SPD2/Seq01/Shot010/Layout` yields:
- **P4**: `//depot/projects/SPD2/Seq01/Shot010/Layout/Previz/shot.ma` (Unversioned)
- **Local**: `D:/Work/SPD2/Seq01/Shot010/Layout/Previz/shot_v001.ma` (Versioned)

This setup allows for infinite flexibility by simply adding new Step configs (e.g., `Anim`, `Lighting`) without changing the core logic.




