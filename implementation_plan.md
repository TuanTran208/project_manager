# SPD2 Consolidation Plan

## Goal
Restructure the `SPD2` project to use a nested folder layout and implement advanced path resolution using `step`, `category`, and `version` variables.

## Folder Structure
We will move from a flat `configs/SPD2/` structure to a fully nested one:
```
configs/
  SPD2/
    SPD2.json
    Seq01/
      Seq01.json
      Shot010/
        Shot010.json
        Layout/
          Layout.json
      Shot020/
        Shot020.json
    Seq02/
      Seq02.json
      Shot010/
        Shot010.json
```

## Configuration Updates

### 1. Sequence Config (`Seq01.json`)
Define the master path templates using variables.
```json
"environment": {
    "set": {
        "SHOT_PATH_P4": "//depot/projects/{project}/{seq}/{shot}/{step}/{category}/{filename_p4}",
        "SHOT_PATH_LOCAL": "D:/Work/{project}/{seq}/{shot}/{step}/{category}/{filename_local}"
    }
}
```

### 2. Shot Config (`Shot010.json`)
Define the `shot` variable.
```json
"variables": {
    "project": "SPD2",
    "seq": "Seq01",
    "shot": "Shot010"
}
```

### 3. Step Config (`Layout.json`)
Inherits from Shot, defines `step`, `category`, and `version`.
```json
"inherits": true,
"variables": {
    "step": "Layout",
    "category": "Previz",
    "version": "v001",
    "filename_p4": "shot.ma",
    "filename_local": "shot_{version}.ma"
}
```

## Verification
We will create a script `verify_spd2_full.py` to resolve `SPD2/Seq01/Shot010/Layout` and check if the paths are correctly constructed.
