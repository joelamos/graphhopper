import com.graphhopper.reader.dem.*;
import com.graphhopper.storage.DAType;

/** Fills the elevation cache for the tiles with these south-west corners: Elevation folder lat,lon lat,lon... */
public class Elevation {
    public static void main(String[] args) {
        ElevationProvider provider = new MultiSourceElevationProvider(args[0]).setDAType(DAType.MMAP)
                .setAutoRemoveTemporaryFiles(false);
        for (int i = 1; i < args.length; i++) {
            String[] corner = args[i].split(",");
            double lat = Double.parseDouble(corner[0]) + 2.5, lon = Double.parseDouble(corner[1]) + 2.5;
            System.out.println(args[i] + " -> " + provider.getEle(lat, lon) + " m in the middle");
        }
        provider.release();
    }
}
