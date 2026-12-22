import com.graphhopper.reader.dem.SRTMProvider;

/**
 * Fills the elevation cache, so that no timed import has to download tiles.
 *
 * usage: java -cp graphhopper-web.jar FetchElevation.java cache-dir minLat maxLat minLon maxLon
 */
public class FetchElevation {
    public static void main(String[] a) {
        SRTMProvider srtm = new SRTMProvider(a[0]);
        srtm.init();
        for (int lat = Integer.parseInt(a[1]); lat < Integer.parseInt(a[2]); lat++)
            for (int lon = Integer.parseInt(a[3]); lon < Integer.parseInt(a[4]); lon++)
                System.out.println(lat + " " + lon + " " + srtm.getEle(lat + 0.5, lon + 0.5));
        srtm.release();
    }
}
