"""
JSON Manager Module - Unified Design & Construction Configuration File Handler
Consolidates all design layer and construction layer JSON data into a single master file.
"""

import json
import os
from typing import Dict, Any, Optional
from datetime import datetime

class DesignConstructionManager:
    """
    Manages unified design & construction JSON file.
    All design and construction configurations are saved in one master JSON file.
    
    Structure:
    {
        "design": {
            "zero_line_config": {...},
            "surface_baseline": {...},
            "construction_baseline": {...},
            "road_surface_baseline": {...},
            "operational_config": {...}
        },
        "construction": {
            "zero_line_config": {...},
            "materials": {
                "material_name": {...},
                ...
            }
        },
        "lane_marking": { ... },
        "reference_assets": {
            "side_wall": { ... },
            "divider": { ... },
            "footpath": { ... }
        },
        "asset_mapping": [ ... ]
    }
    """
    
    MASTER_FILENAME = "design_construction_config.json"
    
    @staticmethod
    def get_master_path(layer_root: str) -> str:
        """Get the full path to the master JSON file"""
        return os.path.join(layer_root, DesignConstructionManager.MASTER_FILENAME)
    
    @staticmethod
    def get_default_structure() -> Dict[str, Any]:
        """Get the default empty structure for master JSON"""
        return {
            "design": {
                "zero_line_config": None,
                "surface_baseline": None,
                "construction_baseline": None,
                "road_surface_baseline": None,
                "operational_config": None,
                "polygon_points": None
            },
            "construction": {
                "zero_line_config": None,
                "materials": {}
            },
            "lane_marking": None,
            "reference_assets": {
                "side_wall": None,
                "divider": None,
                "footpath": None,
                "road_markings": None
            },
            "asset_mapping": None
        }
    
    @staticmethod
    def load_master(layer_root: str) -> Dict[str, Any]:
        """
        Load master JSON file. If it doesn't exist, return default structure.
        
        Args:
            layer_root (str): Path to the design or construction layer root directory
            
        Returns:
            dict: Master configuration dictionary
        """
        path = DesignConstructionManager.get_master_path(layer_root)
        
        if os.path.exists(path):
            try:
                # ===== VEDANT CHANGE handle_empty_master_json START | 24-11-2026 14:55 handle empty 0-byte master JSON safely =====
                if os.path.getsize(path) == 0:
                    return DesignConstructionManager.get_default_structure()
                with open(path, 'r', encoding='utf-8') as f:
                    content = f.read().strip()
                    if not content:
                        return DesignConstructionManager.get_default_structure()
                    data = json.loads(content)
                    return data
                # ===== VEDANT CHANGE handle_empty_master_json END | 24-11-2026 14:55 =====
            except Exception as e:
                print(f"ERROR loading master JSON from {path}: {str(e)}")
                return DesignConstructionManager.get_default_structure()
        
        return DesignConstructionManager.get_default_structure()
    
    @staticmethod
    def save_master(layer_root: str, data: Dict[str, Any]) -> bool:
        """
        Save master JSON file.
        
        Args:
            layer_root (str): Path to the design or construction layer root directory
            data (dict): Master configuration dictionary to save
            
        Returns:
            bool: True if successful, False otherwise
        """
        # ===== VEDANT CHANGE safe_numpy_json_save START | 23-09-2026 =====
        # Convert NumPy values and replace the master file only after a complete write.
        path = DesignConstructionManager.get_master_path(layer_root)
        temp_path = f"{path}.tmp"

        def json_value(value):
            if hasattr(value, "tolist"):
                return value.tolist()
            if hasattr(value, "item"):
                return value.item()
            raise TypeError(f"Object of type {type(value).__name__} is not JSON serializable")
        
        try:
            # Ensure directory exists
            os.makedirs(layer_root, exist_ok=True)
            
            with open(temp_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False, default=json_value)
                f.flush()
                os.fsync(f.fileno())
            os.replace(temp_path, path)
            return True
        except Exception as e:
            if os.path.exists(temp_path):
                try:
                    os.remove(temp_path)
                except OSError:
                    pass
            print(f"ERROR saving master JSON to {path}: {str(e)}")
            return False
        # ===== VEDANT CHANGE safe_numpy_json_save END | 23-09-2026 =====
    
    @staticmethod
    def set_design_zero_line_config(layer_root: str, config: Dict[str, Any]) -> bool:
        """
        Set zero line configuration for design layer.
        
        Args:
            layer_root (str): Path to the design layer root directory
            config (dict): Zero line configuration data
            
        Returns:
            bool: True if successful
        """
        data = DesignConstructionManager.load_master(layer_root)
        data["design"]["zero_line_config"] = config
        return DesignConstructionManager.save_master(layer_root, data)
    
    @staticmethod
    def get_design_zero_line_config(layer_root: str) -> Optional[Dict[str, Any]]:
        """
        Get zero line configuration from design layer.
        
        Args:
            layer_root (str): Path to the design layer root directory
            
        Returns:
            dict or None: Zero line configuration or None if not found
        """
        data = DesignConstructionManager.load_master(layer_root)
        return data.get("design", {}).get("zero_line_config")
    
    @staticmethod
    def set_design_surface_baseline(layer_root: str, surface_baseline: Dict[str, Any]) -> bool:
        """
        Set surface baseline for design layer.
        
        Args:
            layer_root (str): Path to the design layer root directory
            surface_baseline (dict): Surface baseline data
            
        Returns:
            bool: True if successful
        """
        data = DesignConstructionManager.load_master(layer_root)
        data["design"]["surface_baseline"] = surface_baseline
        return DesignConstructionManager.save_master(layer_root, data)
    
    @staticmethod
    def get_design_surface_baseline(layer_root: str) -> Optional[Dict[str, Any]]:
        """
        Get surface baseline from design layer.
        
        Args:
            layer_root (str): Path to the design layer root directory
            
        Returns:
            dict or None: Surface baseline or None if not found
        """
        data = DesignConstructionManager.load_master(layer_root)
        return data.get("design", {}).get("surface_baseline")
    
    @staticmethod
    def set_design_construction_baseline(layer_root: str, construction_baseline: Dict[str, Any]) -> bool:
        """
        Set construction baseline for design layer.
        
        Args:
            layer_root (str): Path to the design layer root directory
            construction_baseline (dict): Construction baseline data
            
        Returns:
            bool: True if successful
        """
        data = DesignConstructionManager.load_master(layer_root)
        data["design"]["construction_baseline"] = construction_baseline
        return DesignConstructionManager.save_master(layer_root, data)
    
    @staticmethod
    def get_design_construction_baseline(layer_root: str) -> Optional[Dict[str, Any]]:
        """
        Get construction baseline from design layer.
        
        Args:
            layer_root (str): Path to the design layer root directory
            
        Returns:
            dict or None: Construction baseline or None if not found
        """
        data = DesignConstructionManager.load_master(layer_root)
        return data.get("design", {}).get("construction_baseline")
    
    @staticmethod
    def set_design_road_surface_baseline(layer_root: str, road_surface_baseline: Dict[str, Any]) -> bool:
        """
        Set road surface baseline for design layer.
        
        Args:
            layer_root (str): Path to the design layer root directory
            road_surface_baseline (dict): Road surface baseline data
            
        Returns:
            bool: True if successful
        """
        data = DesignConstructionManager.load_master(layer_root)
        data["design"]["road_surface_baseline"] = road_surface_baseline
        return DesignConstructionManager.save_master(layer_root, data)
    
    @staticmethod
    def get_design_road_surface_baseline(layer_root: str) -> Optional[Dict[str, Any]]:
        """
        Get road surface baseline from design layer.
        
        Args:
            layer_root (str): Path to the design layer root directory
            
        Returns:
            dict or None: Road surface baseline or None if not found
        """
        data = DesignConstructionManager.load_master(layer_root)
        return data.get("design", {}).get("road_surface_baseline")
    # by vedant 17-9-2026
    @staticmethod
    def set_design_projection_line(layer_root: str, projection_line: Dict[str, Any]) -> bool:
        """
        Set projection line for design layer.
        
        Args:
            layer_root (str): Path to the design layer root directory
            projection_line (dict): Projection line data
            
        Returns:
            bool: True if successful
        """
        data = DesignConstructionManager.load_master(layer_root)
        data["design"]["projection_line"] = projection_line
        return DesignConstructionManager.save_master(layer_root, data)
    
    @staticmethod
    def get_design_projection_line(layer_root: str) -> Optional[Dict[str, Any]]:
        """
        Get projection line from design layer.
        
        Args:
            layer_root (str): Path to the design layer root directory
            
        Returns:
            dict or None: Projection line or None if not found
        """
        data = DesignConstructionManager.load_master(layer_root)
        return data.get("design", {}).get("projection_line")

    @staticmethod
    def set_design_operational_config(layer_root: str, operational_config: Dict[str, Any]) -> bool:
        """
        Set operational configuration for design layer.
        
        Args:
            layer_root (str): Path to the design layer root directory
            operational_config (dict): Operational configuration data
            
        Returns:
            bool: True if successful
        """
        data = DesignConstructionManager.load_master(layer_root)
        data["design"]["operational_config"] = operational_config
        return DesignConstructionManager.save_master(layer_root, data)
    
    @staticmethod
    def get_design_operational_config(layer_root: str) -> Optional[Dict[str, Any]]:
        """
        Get operational configuration from design layer.
        
        Args:
            layer_root (str): Path to the design layer root directory
            
        Returns:
            dict or None: Operational configuration or None if not found
        """
        data = DesignConstructionManager.load_master(layer_root)
        return data.get("design", {}).get("operational_config")

    @staticmethod
    def set_design_polygon_points(layer_root: str, polygon_points: list) -> bool:
        """
        Set polygon points for design layer.
        
        Args:
            layer_root (str): Path to the design layer root directory
            polygon_points (list): Polygon points data
            
        Returns:
            bool: True if successful
        """
        data = DesignConstructionManager.load_master(layer_root)
        data["design"]["polygon_points"] = polygon_points
        return DesignConstructionManager.save_master(layer_root, data)
    
    @staticmethod
    def get_design_polygon_points(layer_root: str) -> Optional[list]:
        """
        Get polygon points from design layer.
        
        Args:
            layer_root (str): Path to the design layer root directory
            
        Returns:
            list or None: Polygon points or None if not found
        """
        data = DesignConstructionManager.load_master(layer_root)
        return data.get("design", {}).get("polygon_points")
    
    @staticmethod
    def set_design_lane_marking(layer_root: str, lane_marking: Dict[str, Any]) -> bool:
        """
        Set lane marking for design layer.
        
        Args:
            layer_root (str): Path to the design layer root directory
            lane_marking (dict): Lane marking data
            
        Returns:
            bool: True if successful
        """
        data = DesignConstructionManager.load_master(layer_root)
        data["design"]["lane_marking"] = lane_marking
        return DesignConstructionManager.save_master(layer_root, data)
    
    @staticmethod
    def get_design_lane_marking(layer_root: str) -> Optional[Dict[str, Any]]:
        """
        Get lane marking from design layer.
        
        Args:
            layer_root (str): Path to the design layer root directory
            
        Returns:
            dict or None: Lane marking or None if not found
        """
        data = DesignConstructionManager.load_master(layer_root)
        return data.get("design", {}).get("lane_marking")
    
    @staticmethod
    def set_design_asset_mapping(layer_root: str, asset_mapping: Dict[str, Any]) -> bool:
        """
        Set asset mapping for design layer.
        
        Args:
            layer_root (str): Path to the design layer root directory
            asset_mapping (dict): Asset mapping data
            
        Returns:
            bool: True if successful
        """
        data = DesignConstructionManager.load_master(layer_root)
        data["design"]["asset_mapping"] = asset_mapping
        return DesignConstructionManager.save_master(layer_root, data)
    
    @staticmethod
    def get_design_asset_mapping(layer_root: str) -> Optional[Dict[str, Any]]:
        """
        Get asset mapping from design layer.
        
        Args:
            layer_root (str): Path to the design layer root directory
            
        Returns:
            dict or None: Asset mapping or None if not found
        """
        data = DesignConstructionManager.load_master(layer_root)
        return data.get("design", {}).get("asset_mapping")

    # ==================== HELPER FUNCTIONS FOR LOADING FROM UNIFIED FILE ====================
    
    @staticmethod
    def load_baseline_from_unified(layer_root: str, baseline_key: str) -> Optional[Dict[str, Any]]:
        """
        Load a specific baseline from the unified design_construction_config.json file.
        Used by dialogs and other functions to reference baseline data.
        
        Args:
            layer_root (str): Path to the design layer root directory
            baseline_key (str): Key name like 'surface_baseline', 'construction_baseline', 
                              'road_surface_baseline', 'operational_config', etc.
            
        Returns:
            dict or None: Baseline data or None if not found
        """
        try:
            master_path = DesignConstructionManager.get_master_path(layer_root)
            if os.path.exists(master_path):
                with open(master_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    val = data.get("design", {}).get(baseline_key)
                    if val is not None:
                        return val
                    if baseline_key in data:
                        return data[baseline_key]
                    var_map = {
                        "road_surface_baseline": ["road_surface", "road_surface_line"],
                        "deck_line": ["deck", "deck_baseline", "deck_line_baseline", "Deck Line"],
                        "deck": ["deck_line", "deck_baseline", "deck_line_baseline"],
                        "projection_line": ["Projection_baseline", "projection_line_baseline", "projection_baseline"]
                    }
                    if baseline_key in var_map:
                        for v_k in var_map[baseline_key]:
                            if v_k in data.get("design", {}):
                                return data["design"][v_k]
                            if v_k in data:
                                return data[v_k]
            fn_map = {
                "road_surface_baseline": ["road_surface_baseline.json", "road_surface.json"],
                "deck_line": ["deck_line_baseline.json", "deck_line.json", "deck.json"],
                "deck": ["decks.json", "deck_line_baseline.json", "deck_line.json"],
                "projection_line": ["projection_line_baseline.json", "projection_line.json"],
                "surface_baseline": ["surface_baseline.json", "surface.json"],
                "construction_baseline": ["construction_baseline.json", "construction.json"]
            }
            if baseline_key in fn_map:
                for fn in fn_map[baseline_key]:
                    fp = os.path.join(layer_root, fn)
                    if os.path.exists(fp):
                        with open(fp, 'r', encoding='utf-8') as f:
                            return json.load(f)
            else:
                fp = os.path.join(layer_root, f"{baseline_key}.json")
                if os.path.exists(fp):
                    with open(fp, 'r', encoding='utf-8') as f:
                        return json.load(f)
        except Exception as e:
            print(f"Error loading baseline {baseline_key} from unified file: {e}")
        return None

    @staticmethod
    def load_all_baselines_from_unified(layer_root: str) -> Dict[str, Any]:
        """
        Load all baselines from the unified design_construction_config.json file.
        Supports both nested 'design' wrapper and flat/top-level keys (e.g. Bridge layers).
        
        Args:
            layer_root (str): Path to the design layer root directory
            
        Returns:
            dict: Dictionary containing all design baselines and configs
        """
        try:
            master_path = DesignConstructionManager.get_master_path(layer_root)
            if os.path.exists(master_path):
                with open(master_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                result = dict(data.get("design", {}))
                for k, v in data.items():
                    if k not in result and k not in ("design", "construction"):
                        result[k] = v
                if "zero_line_config" not in result:
                    for zk in ("Zero_linr_config", "Zero_line_config", "zero_line", "zero_config"):
                        if zk in data:
                            result["zero_line_config"] = data[zk]
                            break
                        if "design" in data and zk in data["design"]:
                            result["zero_line_config"] = data["design"][zk]
                            break
                return result
        except Exception as e:
            print(f"Error loading all baselines from unified file: {e}")
        return {}

    @staticmethod
    def load_baseline_by_type(layer_root: str, baseline_type: str) -> Optional[Dict[str, Any]]:
        """
        Load baseline by its type (e.g., 'Surface', 'Construction', 'Road Surface').
        Searches through all baselines in the unified file.
        
        Args:
            layer_root (str): Path to the design layer root directory
            baseline_type (str): Type to search for (e.g., 'Surface', 'Construction')
            
        Returns:
            dict or None: Baseline data if found, None otherwise
        """
        try:
            all_baselines = DesignConstructionManager.load_all_baselines_from_unified(layer_root)
            for key, baseline_data in all_baselines.items():
                if baseline_data and isinstance(baseline_data, dict):
                    if baseline_data.get("baseline_type") == baseline_type:
                        return baseline_data
        except Exception as e:
            print(f"Error loading baseline by type: {e}")
        return None
    
    @staticmethod
    def load_construction_material_from_unified(layer_root: str, material_name: str) -> Optional[Dict[str, Any]]:
        """
        Load a specific construction material from the unified file.
        
        Args:
            layer_root (str): Path to the construction layer root directory
            material_name (str): Name of the material
            
        Returns:
            dict or None: Material data or None if not found
        """
        try:
            master_path = DesignConstructionManager.get_master_path(layer_root)
            if os.path.exists(master_path):
                with open(master_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    materials = data.get("construction", {}).get("materials", {})
                    return materials.get(material_name)
        except Exception as e:
            print(f"Error loading material {material_name} from unified file: {e}")
        return None
    
    @staticmethod
    def get_construction_zero_line_config(layer_root: str) -> Optional[Dict[str, Any]]:
        """
        Get zero line configuration from construction layer (from unified file).
        
        Args:
            layer_root (str): Path to the construction layer root directory
            
        Returns:
            dict or None: Zero line configuration or None if not found
        """
        data = DesignConstructionManager.load_master(layer_root)
        return data.get("construction", {}).get("zero_line_config")
    
    @staticmethod
    def load_all_construction_materials_from_unified(layer_root: str) -> Dict[str, Any]:
        """
        Load all materials from the unified construction file.
        
        Args:
            layer_root (str): Path to the construction layer root directory
            
        Returns:
            dict: Dictionary containing all construction materials
        """
        try:
            master_path = DesignConstructionManager.get_master_path(layer_root)
            if os.path.exists(master_path):
                with open(master_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    return data.get("construction", {}).get("materials", {})
        except Exception as e:
            print(f"Error loading all materials from unified file: {e}")
        return {}
    
    # ==================== TOP-LEVEL: lane_marking ====================

    @staticmethod
    def set_lane_marking(layer_root: str, lane_marking: Dict[str, Any]) -> bool:
        """
        Save lane marking data as a top-level 'lane_marking' key in the master JSON.

        Args:
            layer_root (str): Path to the design layer root directory
            lane_marking (dict): Lane marking configuration data

        Returns:
            bool: True if successful
        """
        data = DesignConstructionManager.load_master(layer_root)
        data["lane_marking"] = lane_marking
        return DesignConstructionManager.save_master(layer_root, data)

    @staticmethod
    def get_lane_marking(layer_root: str) -> Optional[Dict[str, Any]]:
        """
        Get the top-level lane marking data from the master JSON.

        Args:
            layer_root (str): Path to the design layer root directory

        Returns:
            dict or None: Lane marking data or None if not found
        """
        data = DesignConstructionManager.load_master(layer_root)
        lane_data = data.get("lane_marking")
        if not lane_data:
            lm_path = os.path.join(layer_root, "lane_marking.json")
            if os.path.exists(lm_path):
                try:
                    with open(lm_path, 'r', encoding='utf-8') as f:
                        lane_data = json.load(f)
                except Exception as e:
                    print(f"Error reading lane_marking.json fallback: {e}")
        return lane_data

    # ==================== TOP-LEVEL: reference_assets (side_wall / divider / footpath) ====================

    @staticmethod
    def set_reference_asset(layer_root: str, asset_key: str, asset_data: Dict[str, Any]) -> bool:
        """
        Save a single road reference asset (side_wall | divider | footpath) into the
        top-level 'reference_assets' object of the master JSON.
        Now supports managing multiple elements of the same asset type (e.g. side walls) via dictionary keys based on lane name.
        
        This method can handle two cases:
        1. Single asset with 'lane_name' field: asset_data = {"asset_id": "...", "lane_name": "Left Side Wall", ...}
           -> Will be stored as: reference_assets[asset_key]["Left Side Wall"] = asset_data
        
        2. Dictionary of assets: asset_data = {"Left Side Wall": {...}, "Right Side Wall": {...}}
           -> Will be stored as: reference_assets[asset_key] = asset_data (for drop mode compatibility)

        Args:
            layer_root (str): Path to the design layer root directory
            asset_key (str): One of 'side_wall', 'divider', 'footpath'
            asset_data (dict): Either a single asset config with lane_name, or a dict of assets

        Returns:
            bool: True if successful
        """
        data = DesignConstructionManager.load_master(layer_root)
        if "reference_assets" not in data or not isinstance(data["reference_assets"], dict):
            data["reference_assets"] = {"side_wall": {}, "divider": {}, "footpath": {}}
        
        # Check if asset_data is a single asset or a dict of assets
        # A single asset will have 'asset_id' or 'lane_name' but NOT have all values as dicts
        is_single_asset = isinstance(asset_data, dict) and (
            'asset_id' in asset_data or 'lane_name' in asset_data or
            (asset_data and not all(isinstance(v, dict) for v in asset_data.values() if isinstance(v, dict)))
        )
        
        if is_single_asset:
            # Handle single asset case - extract lane_name and store under that key
            lane_name = asset_data.get("lane_name", "").strip()
            if not lane_name:
                raise ValueError(f"asset_data must contain 'lane_name'. Received: {asset_data}")
            
            # Ensure the category is a dict
            if not isinstance(data["reference_assets"].get(asset_key), dict):
                if data["reference_assets"].get(asset_key) is not None:
                    # Convert old single object format
                    old_obj = data["reference_assets"][asset_key]
                    old_name = old_obj.get("lane_name", "")
                    if old_name:
                        data["reference_assets"][asset_key] = {old_name: old_obj}
                    else:
                        data["reference_assets"][asset_key] = {}
                else:
                    data["reference_assets"][asset_key] = {}
            
            # Store single asset under its lane_name
            data["reference_assets"][asset_key][lane_name] = asset_data
        else:
            # Handle dict of assets case (for drop/bulk operations)
            # asset_data is like {"Left Side Wall": {...}, "Right Side Wall": {...}}
            data["reference_assets"][asset_key] = asset_data
        
        return DesignConstructionManager.save_master(layer_root, data)

    @staticmethod
    def get_reference_asset(layer_root: str, asset_key: str, lane_name: str = None) -> Optional[Dict[str, Any]]:
        """
        Get a specific reference asset. If it's a dict with multiple walls, return the dict or first one depending on usage.

        Args:
            layer_root (str): Path to the design layer root directory
            asset_key (str): One of 'side_wall', 'divider', 'footpath'
            lane_name (str, optional): If provided, returns the specific asset for that lane.

        Returns:
            dict or None: Asset data or None
        """
        data = DesignConstructionManager.load_master(layer_root)
        asset_obj = data.get("reference_assets", {}).get(asset_key)
        
        if isinstance(asset_obj, dict):
            if lane_name and lane_name in asset_obj:
                return asset_obj[lane_name]
            elif asset_obj and "asset_id" not in asset_obj:
                # If it's a dictionary of multiple assets but no specific lane requested, 
                # just return the whole dict of assets or fallback mechanism needed for legacy calls.
                return asset_obj
        return asset_obj

    # ===== VEDANT CHANGE drainage_culvert_in_pipeline_material_config START | 28-10-2026 =====
    # Save and retrieve complete drainage culvert system only in pipeline_material_config.json
    @staticmethod
    def _find_pipeline_config_path(layer_root: str) -> str:
        """Find the pipeline_material_config.json file for the given layer or its parent worksheet."""
        if not layer_root:
            return ""
        # ===== VEDANT CHANGE prioritize_pipeline_material_config START | 29-10-2026 =====
        # Check if candidate pipeline file contains actual drainage culvert configuration
        def _has_culvert(path: str) -> bool:
            if not os.path.exists(path):
                return False
            try:
                with open(path, 'r', encoding='utf-8') as pf:
                    data = json.load(pf)
                if isinstance(data.get("pipeline_material_config"), dict) and data["pipeline_material_config"].get("drainage_culvert"):
                    return True
                if data.get("drainage_culvert"):
                    return True
                if isinstance(data.get("assets"), dict) and data["assets"].get("drainage_culvert"):
                    return True
            except Exception:
                pass
            return False
        # ===== VEDANT CHANGE prioritize_pipeline_material_config END | 29-10-2026 =====

        # ===== VEDANT CHANGE pipeline_folder_path_resolution START | 30-10-2026 14:15 =====
        # Check if layer_root is already a dedicated pipeline layer folder
        norm_root = layer_root.replace('\\', '/').rstrip('/')
        is_in_designs = "/designs/" in f"{norm_root}/".lower()
        req_design = os.path.basename(norm_root) if is_in_designs else ""
        is_in_designs_or_const = any(f"/{x}/" in f"{norm_root}/".lower() for x in ["designs", "construction", "merger", "measurements"])
        direct = os.path.join(layer_root, "pipeline_material_config.json")
        if not is_in_designs_or_const:
            if os.path.exists(direct) or "pipe" in os.path.basename(layer_root).lower():
                return direct

        # ===== VEDANT CHANGE pipeline_design_link_fallback START | 03-11-2026 11:58 =====
        # Match pipeline layer to design layer using pipeline config and design_layer_config.txt
        def _matches_design(cand_path: str, req_d: str) -> bool:
            if not req_d:
                return True
            try:
                with open(cand_path, 'r', encoding='utf-8') as cf:
                    cdata = json.load(cf)
                sel_d = str(cdata.get("selected_design_layer", "")).strip().lower()
                if not sel_d or sel_d == "none":
                    cfg_txt = os.path.join(os.path.dirname(cand_path), "design_layer_config.txt")
                    if os.path.exists(cfg_txt):
                        with open(cfg_txt, 'r', encoding='utf-8') as tf:
                            tdata = json.load(tf)
                        sel_d = str(tdata.get("pipeline_design_layer") or tdata.get("selected_design_layer", "")).strip().lower()
                r_d = str(req_d).strip().lower()
                if not sel_d or sel_d == "none":
                    return True
                return sel_d == r_d or r_d.endswith(sel_d) or sel_d.endswith(r_d)
            except Exception:
                return False
        # ===== VEDANT CHANGE pipeline_design_link_fallback END | 03-11-2026 11:58 =====

        # Find worksheet root folder
        curr = layer_root
        ws_root = None
        for _ in range(4):
            parent = os.path.dirname(curr)
            if not parent or parent == curr:
                break
            if os.path.basename(parent).lower() in ["designs", "construction", "merger", "measurements", "pipeline", "pipelines"]:
                ws_root = os.path.dirname(parent)
                break
            if os.path.exists(os.path.join(parent, "worksheet_config.txt")):
                ws_root = parent
                break
            curr = parent

        if not ws_root:
            ws_root = os.path.dirname(layer_root) if is_in_designs_or_const else layer_root

        # 1. Search inside pipeline and pipelines subfolders under worksheet root
        cand_files = []
        cfg_candidates = ["pipeline_material_config.json", "pipeline_construction_config.json", "pipeline_cunstruction_config.json"]
        for p_sub in ["pipeline", "pipelines"]:
            p_dir = os.path.join(ws_root, p_sub)
            if os.path.exists(p_dir):
                for item in sorted(os.listdir(p_dir)):
                    sub_path = os.path.join(p_dir, item)
                    if os.path.isdir(sub_path):
                        for c_name in cfg_candidates:
                            cand = os.path.join(sub_path, c_name)
                            if os.path.exists(cand):
                                if is_in_designs and not _matches_design(cand, req_design):
                                    continue
                                if _has_culvert(cand):
                                    return cand
                                cand_files.append(cand)

        # 2. Search direct legacy pipeline layer folders under worksheet root
        if os.path.exists(ws_root):
            for item in sorted(os.listdir(ws_root)):
                if item.lower() in ["designs", "construction", "merger", "measurements", "pipeline", "pipelines"]:
                    continue
                sub_path = os.path.join(ws_root, item)
                if os.path.isdir(sub_path):
                    for c_name in cfg_candidates:
                        cand = os.path.join(sub_path, c_name)
                        if os.path.exists(cand):
                            if is_in_designs and not _matches_design(cand, req_design):
                                continue
                            if _has_culvert(cand):
                                return cand
                            cand_files.append(cand)

        if cand_files:
            return cand_files[0]

        # If layer_root is NOT inside designs/construction, allow direct
        if not is_in_designs_or_const:
            return direct
        # NEVER return or create pipeline_material_config.json inside designs or construction
        return ""
        # ===== VEDANT CHANGE pipeline_folder_path_resolution END | 30-10-2026 14:15 =====

    @staticmethod
    def set_drainage_culvert(layer_root: str, drainage_data: Dict[str, Any]) -> bool:
        """
        Save complete drainage culvert network configuration and calculations into
        pipeline_material_config.json only. Supports multiple drainages on distinct lanes/sides.
        """
        pipe_cfg_path = DesignConstructionManager._find_pipeline_config_path(layer_root)
        if not pipe_cfg_path:
            print(f"Warning: No pipeline layer found to save drainage culvert for {layer_root}")
            return False
        # ===== VEDANT CHANGE safe_pipeline_json_load START | 03-11-2026 11:43 =====
        # Safely read pipeline_material_config.json handling 0-byte or empty states gracefully
        pipe_data = {}
        if os.path.exists(pipe_cfg_path) and os.path.getsize(pipe_cfg_path) > 0:
            try:
                with open(pipe_cfg_path, 'r', encoding='utf-8') as pf:
                    content = pf.read().strip()
                    if content:
                        pipe_data = json.loads(content)
            except Exception as e:
                print(f"Error loading {pipe_cfg_path}: {e}")
                pipe_data = {}
        # ===== VEDANT CHANGE safe_pipeline_json_load END | 03-11-2026 11:43 =====

        if not pipe_data:
            pipe_data = {
                "layer_name": os.path.basename(os.path.dirname(pipe_cfg_path)),
                "created_at": datetime.now().isoformat(),
                "is_pipeline": True,
                "pipeline_material_config": {}
            }

        # ===== VEDANT CHANGE preserve_pipeline_design_link START | 03-11-2026 11:58 =====
        # Ensure selected_design_layer is preserved from design_layer_config.txt if missing (unless urban domain)
        # ===== VEDANT CHANGE urban_pipeline_domain_json_support START | 23-11-2026 11:28 preserve urban domain and None design layer for urban pipeline =====
        # VEDANT CHANGE fix_highway_vs_urban_pipelayer_detection START | 30-11-2026 09:17 never overwrite highway pipeline_domain/selected_design_layer with urban
        _pipe_is_highway = (
            str(pipe_data.get("pipeline_domain", "")).strip().lower() == "highway"
            and str(pipe_data.get("selected_design_layer", "")).strip().lower() not in ("", "none", "null")
        )
        is_urban_domain = (not _pipe_is_highway) and (
            str(pipe_data.get("pipeline_domain", "")).lower() == "urban"
            or str(drainage_data.get("pipeline_domain", "")).lower() == "urban"
            or str(drainage_data.get("reference_mode", "")).lower() == "urban"
        )
        # // VEDANT CHANGE fix_highway_vs_urban_pipelayer_detection END | 30-11-2026 09:17
        if is_urban_domain:
            pipe_data["pipeline_domain"] = "urban"
            pipe_data["selected_design_layer"] = "None"
        elif not pipe_data.get("selected_design_layer") or pipe_data.get("selected_design_layer") == "None":
            txt_cfg = os.path.join(os.path.dirname(pipe_cfg_path), "design_layer_config.txt")
            if os.path.exists(txt_cfg):
                try:
                    with open(txt_cfg, 'r', encoding='utf-8') as tf:
                        tdata = json.load(tf)
                    if str(tdata.get("pipeline_domain", "")).lower() == "urban" or str(tdata.get("pipeline_type", "")).lower() == "urban":
                        pipe_data["pipeline_domain"] = "urban"
                        pipe_data["selected_design_layer"] = "None"
                    else:
                        pipe_data["selected_design_layer"] = tdata.get("pipeline_design_layer") or tdata.get("selected_design_layer", "design layer 1")
                    if "pipeline_material_layer" in tdata:
                        pipe_data["selected_material_layer"] = tdata["pipeline_material_layer"]
                    if "pipeline_pipe_layer" in tdata:
                        pipe_data["selected_pipe_layer"] = tdata["pipeline_pipe_layer"]
                    if "selected_baseline_reference" in tdata:
                        pipe_data["selected_baseline_reference"] = tdata["selected_baseline_reference"]
                except Exception:
                    pass
        # ===== VEDANT CHANGE urban_pipeline_domain_json_support END | 23-11-2026 11:28 =====
        # ===== VEDANT CHANGE preserve_pipeline_design_link END | 03-11-2026 11:58 =====

        # ===== VEDANT CHANGE clean_drainage_json_pos_id START | 03-11-2026 12:20 =====
        # Match position exactly by reference mode and lane/side so different lanes/sides coexist while same lane/side updates
        sys_type = drainage_data.get('drainage_system_type', 'closed_drainage')
        ref_mode = drainage_data.get('reference_mode') or (drainage_data.get('road_reference') or {}).get('reference_mode') or (drainage_data.get('formation_reference') or {}).get('reference_mode', 'side_of_road' if sys_type == 'open_drainage' else 'below_road')
        ref_lane = drainage_data.get('reference_lane') or (drainage_data.get('road_reference') or {}).get('reference_lane') or (drainage_data.get('formation_reference') or {}).get('selected_lane', 'main')
        ref_side = drainage_data.get('reference_side') or (drainage_data.get('road_reference') or {}).get('reference_side') or (drainage_data.get('formation_reference') or {}).get('selected_side', 'Left')
        pos_id = f"{ref_mode}_{ref_lane if ref_mode == 'below_road' else ref_side}".strip().lower()

        def _is_same_drainage(item):
            if not isinstance(item, dict):
                return False
            itype = item.get('drainage_system_type', 'closed_drainage')
            imode = item.get('reference_mode') or (item.get('road_reference') or {}).get('reference_mode') or (item.get('formation_reference') or {}).get('reference_mode', 'side_of_road' if itype == 'open_drainage' else 'below_road')
            ilane = item.get('reference_lane') or (item.get('road_reference') or {}).get('reference_lane') or (item.get('formation_reference') or {}).get('selected_lane', 'main')
            iside = item.get('reference_side') or (item.get('road_reference') or {}).get('reference_side') or (item.get('formation_reference') or {}).get('selected_side', 'Left')

            if imode != ref_mode:
                return False

            if ref_mode == 'side_of_road':
                s_item = str(iside).strip().lower()
                s_new = str(ref_side).strip().lower()
                return (('left' in s_item and 'left' in s_new) or ('right' in s_item and 'right' in s_new))
            elif ref_mode == 'below_road':
                l_item = str(ilane).strip().lower()
                l_new = str(ref_lane).strip().lower()
                return l_item == l_new

            ipos = f"{imode}_{ilane if imode == 'below_road' else iside}".strip().lower()
            return ipos == pos_id

        # ===== VEDANT CHANGE capture_and_save_drainage_coordinates START | 16-11-2026 16:00 preserve existing coordinates_config on update =====
        def update_collection(existing):
            if existing is None:
                return [drainage_data]
            if isinstance(existing, list):
                old_matching = next((item for item in existing if _is_same_drainage(item)), None)
                if old_matching and "coordinates_config" in old_matching and "coordinates_config" not in drainage_data:
                    drainage_data["coordinates_config"] = old_matching["coordinates_config"]
                res = [item for item in existing if not _is_same_drainage(item)]
                res.append(drainage_data)
                return res
            elif isinstance(existing, dict):
                if _is_same_drainage(existing):
                    if "coordinates_config" in existing and "coordinates_config" not in drainage_data:
                        drainage_data["coordinates_config"] = existing["coordinates_config"]
                    return [drainage_data]
                else:
                    return [existing, drainage_data]
            return [drainage_data]
        # ===== VEDANT CHANGE capture_and_save_drainage_coordinates END | 16-11-2026 16:00 =====
        # ===== VEDANT CHANGE clean_drainage_json_pos_id END | 03-11-2026 12:20 =====

        # ===== VEDANT CHANGE prioritize_pipeline_material_config START | 29-10-2026 =====
        # Prioritize pipeline_material_config dictionary as canonical configuration source
        existing_ref = None
        if isinstance(pipe_data.get("pipeline_material_config"), dict):
            existing_ref = pipe_data["pipeline_material_config"].get("drainage_culvert")
        if not existing_ref:
            existing_ref = pipe_data.get("drainage_culvert")
        if not existing_ref and isinstance(pipe_data.get("assets"), dict):
            existing_ref = pipe_data["assets"].get("drainage_culvert")
        # ===== VEDANT CHANGE prioritize_pipeline_material_config END | 29-10-2026 =====

        updated_list = update_collection(existing_ref)

        # ===== VEDANT CHANGE single_source_drainage_culvert START | 29-10-2026 =====
        # Store drainage culvert in exactly one canonical location and remove root-level duplicate
        if "drainage_culvert" in pipe_data:
            del pipe_data["drainage_culvert"]
        if not isinstance(pipe_data.get("pipeline_material_config"), dict):
            pipe_data["pipeline_material_config"] = {}
        pipe_data["pipeline_material_config"]["drainage_culvert"] = updated_list
        # ===== VEDANT CHANGE single_source_drainage_culvert END | 29-10-2026 =====

        # ===== VEDANT CHANGE atomic_pipeline_json_save START | 03-11-2026 11:43 =====
        # Atomic write with temp file to prevent 0-byte truncation while other processes read
        try:
            os.makedirs(os.path.dirname(pipe_cfg_path), exist_ok=True)
            json_str = json.dumps(pipe_data, indent=4, default=str)
            temp_cfg_path = pipe_cfg_path + ".tmp"
            with open(temp_cfg_path, 'w', encoding='utf-8') as pf:
                pf.write(json_str)
            os.replace(temp_cfg_path, pipe_cfg_path)
        except Exception as write_err:
            print(f"Error saving to {pipe_cfg_path}: {write_err}")
            return False
        # ===== VEDANT CHANGE atomic_pipeline_json_save END | 03-11-2026 11:43 =====

        # Remove drainage_culvert from design_construction_config.json so it only resides in pipeline_material_config.json
        try:
            master_data = DesignConstructionManager.load_master(layer_root)
            changed = False
            if "reference_assets" in master_data and isinstance(master_data["reference_assets"], dict):
                if "drainage_culvert" in master_data["reference_assets"]:
                    del master_data["reference_assets"]["drainage_culvert"]
                    changed = True
            if "assets" in master_data and isinstance(master_data["assets"], dict):
                if "drainage_culvert" in master_data["assets"]:
                    del master_data["assets"]["drainage_culvert"]
                    changed = True
            if changed:
                DesignConstructionManager.save_master(layer_root, master_data)
        except Exception:
            pass

        return True

    @staticmethod
    def get_drainage_culvert(layer_root: str) -> Optional[Any]:
        """
        Get complete drainage culvert configuration from pipeline_material_config.json.
        Falls back to design_construction_config.json if not found in pipeline_material_config.json.
        """
        if layer_root:
            pipe_cfg_path = DesignConstructionManager._find_pipeline_config_path(layer_root)
            if pipe_cfg_path and os.path.exists(pipe_cfg_path) and os.path.getsize(pipe_cfg_path) > 0:
                try:
                    with open(pipe_cfg_path, 'r', encoding='utf-8') as pf:
                        content = pf.read().strip()
                        pdata = json.loads(content) if content else {}
                    # ===== VEDANT CHANGE prioritize_pipeline_material_config START | 29-10-2026 =====
                    # Prioritize pipeline_material_config dictionary as canonical configuration source
                    culvert = None
                    if isinstance(pdata.get("pipeline_material_config"), dict):
                        culvert = pdata["pipeline_material_config"].get("drainage_culvert")
                    if not culvert:
                        culvert = pdata.get("drainage_culvert")
                    if not culvert and isinstance(pdata.get("assets"), dict):
                        culvert = pdata["assets"].get("drainage_culvert")
                    if culvert:
                        return culvert
                    # ===== VEDANT CHANGE prioritize_pipeline_material_config END | 29-10-2026 =====
                except Exception as e:
                    print(f"Error reading {pipe_cfg_path}: {e}")

        # Fallback to master design_construction_config.json for older datasets
        data = DesignConstructionManager.load_master(layer_root)
        if "reference_assets" in data and isinstance(data["reference_assets"], dict):
            culvert = data["reference_assets"].get("drainage_culvert")
            if culvert:
                return culvert
            return None

        if "assets" in data and isinstance(data["assets"], dict):
            return data["assets"].get("drainage_culvert")
        return None
    # ===== VEDANT CHANGE drainage_culvert_in_pipeline_material_config END | 28-10-2026 =====

    @staticmethod
    def get_all_reference_assets(layer_root: str) -> Dict[str, Any]:
        """
        Get the entire 'reference_assets' block from the master JSON.

        Args:
            layer_root (str): Path to the design layer root directory

        Returns:
            dict: flattened dictionary of all assets across categories for easy consumption
        """
        data = DesignConstructionManager.load_master(layer_root)
        ref_assets = data.get("reference_assets") or data.get("refernce_assets") or {}
        
        flattened = {}
        for key, val in ref_assets.items():
            if val is None:
                continue
            if isinstance(val, dict):
                if "asset_id" in val or "from_km" in val or "from_chainage" in val:
                    flattened[f"{key}_default"] = val
                else:
                    for sub_k, sub_val in val.items():
                        if isinstance(sub_val, (dict, list)):
                            flattened[f"{key}_{sub_k}"] = sub_val
                        else:
                            flattened[f"{key}"] = val
            elif isinstance(val, list):
                flattened[key] = val
            else:
                flattened[f"{key}"] = val

        # ===== VEDANT CHANGE single_source_of_truth_assets START | 05-10-2026 =====
        # Only check legacy standalone files if master JSON does NOT exist.
        # When design_construction_config.json exists, reference_assets is the single source of truth;
        # user deletions from JSON must never be resurrected by old leftover files.
        master_path = DesignConstructionManager.get_master_path(layer_root)
        if not os.path.exists(master_path):
            file_asset_map = {
                "side_wall": ["side_wall.json", "side_wall_config.json"],
                "anti_crash_barrier": ["bridge_anti_crash_barrier.json", "anti_crash_barrier.json"],
                "divider": ["divider.json", "Divider.json"],
                "footpath": ["footpath.json", "foothpath.json", "Foothpath.json"]
            }
            for a_key, filenames in file_asset_map.items():
                if not any(k.startswith(a_key) for k in flattened):
                    for fn in filenames:
                        fp = os.path.join(layer_root, fn)
                        if os.path.exists(fp):
                            try:
                                with open(fp, 'r', encoding='utf-8') as f:
                                    file_data = json.load(f)
                                if file_data:
                                    if isinstance(file_data, dict):
                                        if "asset_id" in file_data or "from_km" in file_data:
                                            flattened[f"{a_key}_default"] = file_data
                                        else:
                                            for sub_k, sub_val in file_data.items():
                                                if isinstance(sub_val, dict):
                                                    flattened[f"{a_key}_{sub_k}"] = sub_val
                                    elif isinstance(file_data, list):
                                        flattened[a_key] = file_data
                            except Exception as e:
                                print(f"Error loading fallback asset {fp}: {e}")
        # ===== VEDANT CHANGE single_source_of_truth_assets END | 05-10-2026 =====

        return flattened

    # ==================== TOP-LEVEL: asset_mapping ====================

    @staticmethod
    def set_asset_mapping(layer_root: str, asset_mapping) -> bool:
        """
        Save pole/street-light asset mapping list as the top-level 'asset_mapping'
        key in the master JSON.

        Args:
            layer_root (str): Path to the design layer root directory
            asset_mapping (list | dict): Asset mapping data (usually a list of records)

        Returns:
            bool: True if successful
        """
        data = DesignConstructionManager.load_master(layer_root)
        data["asset_mapping"] = asset_mapping
        return DesignConstructionManager.save_master(layer_root, data)

    @staticmethod
    def get_asset_mapping(layer_root: str):
        """
        Get the top-level asset mapping data from the master JSON.

        Args:
            layer_root (str): Path to the design layer root directory

        Returns:
            list | dict | None: Asset mapping data or None
        """
        data = DesignConstructionManager.load_master(layer_root)
        return data.get("asset_mapping")

    @staticmethod
    def append_asset_mapping_record(layer_root: str, record: Dict[str, Any]) -> bool:
        """
        Append a single asset mapping record to the top-level 'asset_mapping' list.
        If the list doesn't exist yet it is created.

        Args:
            layer_root (str): Path to the design layer root directory
            record (dict): A single pole/asset mapping record

        Returns:
            bool: True if successful
        """
        data = DesignConstructionManager.load_master(layer_root)
        existing = data.get("asset_mapping") or []
        if not isinstance(existing, list):
            existing = [existing]
        existing.append(record)
        data["asset_mapping"] = existing
        return DesignConstructionManager.save_master(layer_root, data)
    
    # ===== VEDANT CHANGE road_embankment START | 21-09-2026 =====
    # ===== VEDANT CHANGE re_enable_embankment START | 23-09-2026 =====
    # Re-enable road embankment JSON persistence methods as requested.
    @staticmethod
    def set_road_embankment_config(layer_root: str, embankment_config: Dict[str, Any]) -> bool:
        """
        Save road embankment calculation and subgrade data under 'road_embankment' namespace.

        Args:
            layer_root (str): Path to the design layer root directory
            embankment_config (dict): Road embankment configuration data

        Returns:
            bool: True if successful
        """
        data = DesignConstructionManager.load_master(layer_root)
        data["road_embankment"] = embankment_config
        return DesignConstructionManager.save_master(layer_root, data)

    @staticmethod
    def get_road_embankment_config(layer_root: str) -> Optional[Dict[str, Any]]:
        """
        Get road embankment configuration from master JSON.

        Args:
            layer_root (str): Path to the design layer root directory

        Returns:
            dict or None: Road embankment configuration or None if not found
        """
        data = DesignConstructionManager.load_master(layer_root)
        return data.get("road_embankment")
    # ===== VEDANT CHANGE re_enable_embankment END | 23-09-2026 =====
    # ===== VEDANT CHANGE road_embankment END | 21-09-2026 =====
    
    @staticmethod
    def set_construction_material(layer_root: str, material_name: str, material_data: Dict[str, Any]) -> bool:
        """
        Set or update a material in construction layer.
        
        Args:
            layer_root (str): Path to the construction layer root directory
            material_name (str): Name of the material
            material_data (dict): Material configuration data
            
        Returns:
            bool: True if successful
        """
        data = DesignConstructionManager.load_master(layer_root)
        data["construction"]["materials"][material_name] = material_data
        return DesignConstructionManager.save_master(layer_root, data)
    
    @staticmethod
    def get_construction_material(layer_root: str, material_name: str) -> Optional[Dict[str, Any]]:
        """
        Get a specific material from construction layer.
        
        Args:
            layer_root (str): Path to the construction layer root directory
            material_name (str): Name of the material
            
        Returns:
            dict or None: Material data or None if not found
        """
        data = DesignConstructionManager.load_master(layer_root)
        return data.get("construction", {}).get("materials", {}).get(material_name)
    
    @staticmethod
    def get_all_construction_materials(layer_root: str) -> Dict[str, Any]:
        """
        Get all materials from construction layer.
        
        Args:
            layer_root (str): Path to the construction layer root directory
            
        Returns:
            dict: All material configurations
        """
        data = DesignConstructionManager.load_master(layer_root)
        return data.get("construction", {}).get("materials", {})
    
    @staticmethod
    def list_construction_materials(layer_root: str) -> list:
        """
        Get list of all material names in construction layer.
        
        Args:
            layer_root (str): Path to the construction layer root directory
            
        Returns:
            list: List of material names
        """
        materials = DesignConstructionManager.get_all_construction_materials(layer_root)
        return list(materials.keys())
    
    @staticmethod
    def delete_construction_material(layer_root: str, material_name: str) -> bool:
        """
        Delete a material from construction layer.
        
        Args:
            layer_root (str): Path to the construction layer root directory
            material_name (str): Name of the material to delete
            
        Returns:
            bool: True if successful
        """
        data = DesignConstructionManager.load_master(layer_root)
        if material_name in data.get("construction", {}).get("materials", {}):
            del data["construction"]["materials"][material_name]
            return DesignConstructionManager.save_master(layer_root, data)
        return False

    @staticmethod
    def consolidate_design_baselines_from_folder(layer_root: str) -> Dict[str, Any]:
        """
        Consolidate all individual baseline JSON files from design folder
        into the master JSON structure under design.
        
        Also consolidates road asset / lane-marking files into the three new
        top-level sections:
          - lane_marking      <- lane_marking.json
          - reference_assets  <- { side_wall, divider, footpath }
          - asset_mapping     <- assets_mapping.json
        
        Reads files:
        - zero_line_config.json
        - surface_baseline.json
        - construction_baseline.json
        - road_surface_baseline.json
        - operation_config.json  (operational_config)
        - operational_config.json
        - lane_marking.json      -> top-level lane_marking
        - side_wall.json         -> reference_assets.side_wall
        - divider.json           -> reference_assets.divider
        - footpath.json          -> reference_assets.footpath
        - assets_mapping.json    -> top-level asset_mapping
        
        Args:
            layer_root (str): Path to the design layer root directory
            
        Returns:
            Dict: Updated master JSON data with all baselines consolidated
        """
        import glob
        
        # Load or create master JSON
        data = DesignConstructionManager.load_master(layer_root)
        
        # Initialize design if needed
        if "design" not in data:
            data["design"] = {
                "zero_line_config": None,
                "surface_baseline": None,
                "construction_baseline": None,
                "road_surface_baseline": None,
                "operational_config": None,
                "polygon_points": None,
            }

        # Ensure new top-level keys exist
        if "reference_assets" not in data or not isinstance(data.get("reference_assets"), dict):
            data["reference_assets"] = {"side_wall": None, "divider": None, "footpath": None}
        if "lane_marking" not in data:
            data["lane_marking"] = None
        if "asset_mapping" not in data:
            data["asset_mapping"] = None
        
        # ── Design baseline files (mapped under data["design"]) ──────────
        baseline_mappings = {
            "zero_line_config.json": "zero_line_config",
            "surface_baseline.json": "surface_baseline",
            "construction_baseline.json": "construction_baseline",
            "road_surface_baseline.json": "road_surface_baseline",
            "operation_config.json": "operational_config",
            "operational_config.json": "operational_config",
        }
        
        consolidated_count = 0
        
        for filename, design_key in baseline_mappings.items():
            file_path = os.path.join(layer_root, filename)
            if os.path.exists(file_path):
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        baseline_data = json.load(f)
                    data["design"][design_key] = baseline_data
                    consolidated_count += 1
                    print(f"Consolidated {filename} -> design.{design_key}")
                except Exception as e:
                    print(f"Error consolidating baseline from {file_path}: {str(e)})")

        # ── Top-level: lane_marking ──────────────────────────────────────
        lm_path = os.path.join(layer_root, "lane_marking.json")
        if os.path.exists(lm_path):
            try:
                with open(lm_path, 'r', encoding='utf-8') as f:
                    data["lane_marking"] = json.load(f)
                consolidated_count += 1
                print("Consolidated lane_marking.json -> lane_marking")
            except Exception as e:
                print(f"Error consolidating lane_marking.json: {str(e)}")

        # ── Top-level: reference_assets (side_wall, divider, footpath) ──
        ref_asset_files = {
            "side_wall.json": "side_wall",
            "divider.json":   "divider",
            "footpath.json":  "footpath",
        }
        for filename, asset_key in ref_asset_files.items():
            file_path = os.path.join(layer_root, filename)
            if os.path.exists(file_path):
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        data["reference_assets"][asset_key] = json.load(f)
                    consolidated_count += 1
                    print(f"Consolidated {filename} -> reference_assets.{asset_key}")
                except Exception as e:
                    print(f"Error consolidating {filename}: {str(e)}")

        # ── Top-level: asset_mapping (pole / street-light mappings) ─────
        am_path = os.path.join(layer_root, "assets_mapping.json")
        if os.path.exists(am_path):
            try:
                with open(am_path, 'r', encoding='utf-8') as f:
                    data["asset_mapping"] = json.load(f)
                consolidated_count += 1
                print("Consolidated assets_mapping.json -> asset_mapping")
            except Exception as e:
                print(f"Error consolidating assets_mapping.json: {str(e)}")
        
        # Save consolidated data back to master JSON
        if consolidated_count > 0:
            success = DesignConstructionManager.save_master(layer_root, data)
            if success:
                print(f"✓ Consolidated {consolidated_count} file(s) into {DesignConstructionManager.get_master_path(layer_root)}")
            return data
        
        return data

    @staticmethod
    def consolidate_material_lines_from_folder(layer_root: str) -> Dict[str, Any]:
        """
        Consolidate all individual material line JSON files from construction folder
        into the master JSON structure under construction.materials.
        
        Scans for files ending with '_material_line.json' and consolidates them.
        
        Args:
            layer_root (str): Path to the construction layer root directory
            
        Returns:
            Dict: Updated master JSON data with all materials consolidated
        """
        import glob
        
        # Load or create master JSON
        data = DesignConstructionManager.load_master(layer_root)
        
        # Initialize construction.materials if needed
        if "construction" not in data:
            data["construction"] = {}
        if "materials" not in data["construction"]:
            data["construction"]["materials"] = {}
        
        # Find all material line JSON files in construction folder
        # Pattern: *_material_line.json or material_*.json or similar
        pattern1 = os.path.join(layer_root, "*_material_line.json")
        pattern2 = os.path.join(layer_root, "material_*.json")
        
        material_files = glob.glob(pattern1) + glob.glob(pattern2)
        
        consolidated_count = 0
        
        for file_path in material_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    material_data = json.load(f)
                
                # Extract material key (use material_line_id, material_line_name, or filename)
                if isinstance(material_data, dict):
                    # Get identifier for this material
                    mat_key = material_data.get('material_line_id') or \
                              material_data.get('material_line_name') or \
                              material_data.get('material_line_folder') or \
                              os.path.splitext(os.path.basename(file_path))[0]
                    
                    # Merge into master JSON
                    data["construction"]["materials"][mat_key] = material_data
                    consolidated_count += 1
                    
            except Exception as e:
                print(f"Error consolidating material from {file_path}: {str(e)}")
        
        # Save consolidated data back to master JSON
        if consolidated_count > 0:
            DesignConstructionManager.save_master(layer_root, data)
        
        return data

    @staticmethod
    def save_all_design_layer_baselines(layer_root: str, layer_name: str = None,
                                       zero_line_config: Dict[str, Any] = None,
                                       surface_baseline: Dict[str, Any] = None,
                                       construction_baseline: Dict[str, Any] = None,
                                       road_surface_baseline: Dict[str, Any] = None,
                                       deck_line: Dict[str, Any] = None,
                                       projection_line: Dict[str, Any] = None,
                                       operational_config: Dict[str, Any] = None,
                                       saved_by: str = "") -> bool:
        """
        Save all design layer baselines into a SINGLE unified JSON file: design_construction_config.json
        
        File name: design_construction_config.json (ALWAYS uses this name, ignores layer_name)
        File location: layer_root directory
        
        Structure:
        {
            "design": {
                "zero_line_config": {...},
                "surface_baseline": {...},
                "construction_baseline": {...},
                "road_surface_baseline": {...},
                "deck_line": {...},
                "projection_line": {...},
                "operational_config": {...}
            },
            "saved_at": "timestamp",
            "saved_by": "username"
        }
        
        Args:
            layer_root (str): Path to the design layer root directory
            layer_name (str): Ignored - always saves to design_construction_config.json
            zero_line_config (dict): Zero line configuration data
            surface_baseline (dict): Surface baseline data (or None)
            construction_baseline (dict): Construction baseline data (or None)
            road_surface_baseline (dict): Road surface baseline data (or None)
            deck_line (dict): Deck line data (or None)
            projection_line (dict): Projection line data (or None)
            operational_config (dict): Operational configuration (or None)
            saved_by (str): Username or identifier of person saving
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Ensure directory exists
            os.makedirs(layer_root, exist_ok=True)
            
            # ALWAYS use design_construction_config.json filename
            master_filename = "design_construction_config.json"
            master_file_path = os.path.join(layer_root, master_filename)
            
            # Build complete design layer data structure with ALL baselines
            design_data = {
                "zero_line_config": zero_line_config,
                "surface_baseline": surface_baseline,
                "construction_baseline": construction_baseline,
                "road_surface_baseline": road_surface_baseline,
                "deck_line": deck_line,
                "projection_line": projection_line,
                "operational_config": operational_config
            }
            
            # Load existing master JSON to preserve other sections
            master_data = DesignConstructionManager.load_master(layer_root)
            # ===== VEDANT CHANGE preserve_diggings_in_master_save START | 24-11-2026 10:18 preserve all diggings and custom design keys =====
            existing_design = master_data.get("design", {}) if isinstance(master_data.get("design"), dict) else {}
            for k, v in existing_design.items():
                if k not in design_data and v is not None:
                    design_data[k] = v
            # ===== VEDANT CHANGE preserve_diggings_in_master_save END | 24-11-2026 10:18 =====
            master_data["design"] = design_data
            master_data["saved_at"] = datetime.now().isoformat()
            master_data["saved_by"] = saved_by
            
            with open(master_file_path, 'w', encoding='utf-8') as f:
                json.dump(master_data, f, indent=2, ensure_ascii=False)

            
            print(f"✓ All baselines saved to {master_file_path}")
            return True
            
        except Exception as e:
            print(f"ERROR saving all design layer baselines to {layer_root}: {str(e)}")
            return False

    @staticmethod
    def load_all_design_layer_baselines(layer_root: str, layer_name: str) -> Dict[str, Any]:
        """
        Load all design layer baselines from a single layer JSON file.
        
        Args:
            layer_root (str): Path to the design layer root directory
            layer_name (str): Name of the layer (e.g., "layer-1")
            
        Returns:
            dict: Dictionary containing all baselines:
                  {
                      "zero_line_config": {...},
                      "surface_baseline": {...},
                      "construction_baseline": {...},
                      "road_surface_baseline": {...},
                      "operational_config": {...}
                  }
        """
        layer_filename = f"{layer_name}.json"
        layer_file_path = os.path.join(layer_root, layer_filename)
        
        if os.path.exists(layer_file_path):
            try:
                with open(layer_file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    return data
            except Exception as e:
                print(f"Error loading design layer baselines from {layer_file_path}: {str(e)}")
                return {}
        else:
            print(f"Design layer file not found: {layer_file_path}")
            return {}

    @staticmethod
    def get_design_layer_baseline(layer_root: str, layer_name: str, baseline_key: str) -> Optional[Dict[str, Any]]:
        """
        Get a specific baseline from the layer JSON file.
        
        Args:
            layer_root (str): Path to the design layer root directory
            layer_name (str): Name of the layer (e.g., "layer-1")
            baseline_key (str): Key name (e.g., "surface_baseline", "construction_baseline", "operational_config")
            
        Returns:
            dict or None: Baseline data or None if not found
        """
        layer_data = DesignConstructionManager.load_all_design_layer_baselines(layer_root, layer_name)
        return layer_data.get(baseline_key)

# ADINATH CHANGE road_marking_placement START | 04-12-2026 11:23 add road_markings getters and setters in DesignConstructionManager
    @staticmethod
    def get_road_markings(layer_root: str):
        data = DesignConstructionManager.load_master(layer_root)
        items = data.get("road_markings")
        return items if isinstance(items, list) else []

    @staticmethod
    def set_road_markings(layer_root: str, markings) -> bool:
        data = DesignConstructionManager.load_master(layer_root)
        data["road_markings"] = list(markings or [])
        return DesignConstructionManager.save_master(layer_root, data)
# // ADINATH CHANGE road_marking_placement END | 04-12-2026 11:23


def update_design_construction_config(directory_path, key, data):
    """
    Updates the master Design_construction_config.json file with new data for a specific key.
    Creates the file if it doesn't exist.
    """
    output_filepath = os.path.join(directory_path, "Design_construction_config.json")
    
    # Initialize empty config or load existing
    master_config = {}
    if os.path.exists(output_filepath):
        try:
            with open(output_filepath, 'r') as f:
                master_config = json.load(f)
        except Exception as e:
            print(f"Error reading master config: {e}")
            master_config = {}

    # Update the specific component's data
    master_config[key] = data

    # Save back to file
    try:
        os.makedirs(directory_path, exist_ok=True)
        with open(output_filepath, 'w') as f:
            json.dump(master_config, f, indent=4)
        print(f"Successfully saved {key} to master config at {output_filepath}")
        return True
    except Exception as e:
        print(f"Error saving to master config: {e}")
        return False

def load_from_master_config(directory_path, key):
    """
    Reads specific data from the master Design_construction_config.json file.
    Returns the data if found, or None if the file/key doesn't exist.
    """
    master_filepath = os.path.join(directory_path, "Design_construction_config.json")
    if not os.path.exists(master_filepath):
        return None
        
    try:
        with open(master_filepath, 'r') as f:
            master_config = json.load(f)
            return master_config.get(key)
    except Exception as e:
        print(f"Error reading master config for {key}: {e}")
        return None

def get_config_data(directory_path, filename):
    """
    Unified loader that first checks the master config, then falls back to the individual file.
    """
    key = filename.replace('.json', '')
    if key == "zero_line_config": key = "Zero_linr_config"
    elif key == "bridge_components": key = "Bridge_components"
    
    data = load_from_master_config(directory_path, key)
    if data is not None:
        return data
        
    filepath = os.path.join(directory_path, filename)
    if os.path.exists(filepath):
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error reading fallback {filepath}: {e}")
    return None

def merge_design_construction_json(directory_path, output_filepath=None):
    """
    Reads multiple JSON files from a directory and merges them into a single 
    JSON dictionary according to the specified structure.
    Saves it to 'Design_construction_config.json' if output_filepath is provided.
    """
    if output_filepath is None:
        output_filepath = os.path.join(directory_path, "Design_construction_config.json")
    
    def load_json(filename):
        filepath = os.path.join(directory_path, filename)
        if not os.path.exists(filepath) and os.path.exists(filepath + '.json'):
            filepath = filepath + '.json'
        
        if os.path.exists(filepath):
            try:
                with open(filepath, 'r') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error reading {filepath}: {e}")
                return {}
        return {}

    merged_data = {
        "Zero_linr_config": load_json("zero_line_config.json"),
        "Projection_baseline": load_json("projection_line_baseline.json"),
        "Bridge_components": load_json("bridge_components.json"),
        "decks": load_json("decks.json"),
        "lane_marking": load_json("lane_marking.json"),
        "refernce_assets": {
            "side_wall": load_json("side_wall.json"),
            "anti_crash_barrier": load_json("bridge_anti_crash_barrier.json"),
            "Divider": load_json("divider.json"),
            "Foothpath": load_json("foothpath.json")
        },
        "asset_mapping": {
            "one_direction_strret_light_pole": load_json("single_street_light_pole.json"),
            "two_directional_strret_light_pole": load_json("two_directional_strret_light_pole.json"),
            "four_directional_strret_light_pole": load_json("four_directional_strret_light_pole.json"),
            "one_direction_signal_pole": load_json("one_direction_signal_pole.json"),
            "two_direction_signal_pole": load_json("two_direction_signal_pole.json"),
            "four_direction_signal_pole": load_json("four_direction_signal_pole.json")
        }
    }

    try:
        with open(output_filepath, 'w') as f:
            json.dump(merged_data, f, indent=4)
        print(f"Successfully saved merged data to {output_filepath}")
        return merged_data
    except Exception as e:
        print(f"Error saving to {output_filepath}: {e}")
        return None

