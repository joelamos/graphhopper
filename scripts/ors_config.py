"""Write an openrouteservice config. Everything that isn't set here has the default of openrouteservice."""


def write(path, extract, graphs, profile, port=8099, preparation=False, elevation=None, data_access="RAM_STORE", landmarks=True):
    with open(path, "w") as f:
        f.write(f"""server:
  port: {port}
logging:
  file:
    name: {graphs}/ors.log
  level:
    root: WARN
    org.heigit: INFO
    com.graphhopper: INFO
ors:
  engine:
    preparation_mode: {str(preparation).lower()}
    graphs_data_access: {data_access}
    elevation:
      cache_path: {elevation or "elevation_cache"}
    profile_default:
      graph_path: {graphs}
      build:
        source_file: {extract}
        elevation: {str(bool(elevation)).lower()}
        preparation:
          methods:
            lm:
              enabled: {str(landmarks).lower()}
      service:
        maximum_distance: 1000000
        maximum_distance_dynamic_weights: 1000000
        maximum_distance_avoid_areas: 1000000
        maximum_visited_nodes: 100000000
    profiles:
      {profile}:
        enabled: true
        build:
          encoded_values:
            osm_way_id: true
""")
