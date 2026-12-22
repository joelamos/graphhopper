import com.graphhopper.routing.ev.*;
import com.graphhopper.routing.util.*;
import com.graphhopper.storage.*;

/**
 * Prints OSM way ID, bike, mtb and foot network of every edge.
 *
 * usage: java -cp graphhopper-web.jar DumpNetworks.java graph
 */
public class DumpNetworks {
    public static void main(String[] args) {
        GHDirectory dir = new GHDirectory(args[0], DAType.MMAP).setReadOnly(true);
        StorableProperties props = new StorableProperties(dir);
        props.loadExisting();
        EncodingManager em = EncodingManager.fromProperties(props);
        BaseGraph graph = new BaseGraph.Builder(em).setDir(dir).set3D(true).withTurnCosts(em.needsTurnCostsSupport()).build();
        graph.loadExisting();
        IntEncodedValue wayId = em.getIntEncodedValue(OSMWayID.KEY);
        var bike = em.getEnumEncodedValue(BikeNetwork.KEY, RouteNetwork.class);
        var mtb = em.getEnumEncodedValue(MtbNetwork.KEY, RouteNetwork.class);
        var foot = em.getEnumEncodedValue(FootNetwork.KEY, RouteNetwork.class);
        StringBuilder sb = new StringBuilder();
        AllEdgesIterator i = graph.getAllEdges();
        while (i.next()) {
            sb.append(i.get(wayId)).append('\t').append(i.get(bike)).append('\t').append(i.get(mtb)).append('\t').append(i.get(foot)).append('\n');
            if (sb.length() > 1 << 16) {
                System.out.print(sb);
                sb.setLength(0);
            }
        }
        System.out.print(sb);
    }
}
