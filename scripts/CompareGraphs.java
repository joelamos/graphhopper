import com.graphhopper.routing.ev.*;
import com.graphhopper.routing.util.*;
import com.graphhopper.storage.*;
import com.graphhopper.util.*;
import org.heigit.ors.routing.graphhopper.extensions.*;

import java.io.PrintWriter;
import java.nio.file.*;
import java.util.*;

/**
 * Compares every encoded value on every edge of two finished openrouteservice graphs of the same profile and
 * extract, and byte-compares all files in the two folders.
 * <p>
 * usage: CompareGraphs graphA graphB changed-edges.tsv
 */
public class CompareGraphs {
    record Loaded(GraphHopperStorage storage, EncodingManager em) {
    }

    static Loaded load(String folder) {
        StorableProperties properties = new StorableProperties(new GHDirectory(folder, DAType.RAM_STORE));
        if (!properties.loadExisting())
            throw new IllegalArgumentException("no graph in " + folder);
        // the same steps as GraphHopper.buildEncodingManager; loadExisting() checks that the result has the stored layout
        EncodingManager.Builder builder = new EncodingManager.Builder();
        builder.addIfAbsent(new ORSDefaultFlagEncoderFactory(), properties.get("graph.flag_encoders"));
        OrsTagParserFactory parsers = new OrsTagParserFactory(null);
        boolean configured = true; // these come first, then the subnetworks, then what the flag encoder adds itself
        for (String value : properties.get("graph.encoded_values").split(",")) {
            String name = value.split("\\|")[0].trim();
            if (name.endsWith("_subnetwork")) {
                configured = false;
                builder.add(Subnetwork.create(name.substring(0, name.length() - "_subnetwork".length())));
            } else if (configured) {
                builder.addIfAbsent(parsers, name);
            }
        }
        EncodingManager em = builder.build();
        boolean withElevation = "3".equals(properties.get("graph.dimension"));
        GraphHopperStorage storage = new GraphBuilder(em).setDir(new GHDirectory(folder, DAType.MMAP_RO))
                .set3D(withElevation).withTurnCosts(em.needsTurnCostsSupport()).build();
        if (!storage.loadExisting())
            throw new IllegalArgumentException("cannot load " + folder);
        return new Loaded(storage, em);
    }

    static String value(EncodedValue ev, boolean reverse, IntsRef flags) {
        if (ev instanceof EnumEncodedValue<?> e) return e.getEnum(reverse, flags).name();
        if (ev instanceof BooleanEncodedValue e) return "" + e.getBool(reverse, flags);
        if (ev instanceof DecimalEncodedValue e) return "" + e.getDecimal(reverse, flags);
        if (ev instanceof StringEncodedValue e) return "" + e.getString(reverse, flags);
        if (ev instanceof IntEncodedValue e) return "" + e.getInt(reverse, flags);
        throw new IllegalArgumentException("unknown type " + ev.getClass());
    }

    public static void main(String[] args) throws Exception {
        Loaded a = load(args[0]), b = load(args[1]);
        int edges = a.storage.getEdges();
        if (edges != b.storage.getEdges() || a.storage.getNodes() != b.storage.getNodes())
            throw new IllegalStateException("different graph: " + edges + "/" + a.storage.getNodes() + " and "
                    + b.storage.getEdges() + "/" + b.storage.getNodes());

        List<EncodedValue> evsA = a.em.getEncodedValues(), evsB = b.em.getEncodedValues();
        if (!evsA.stream().map(EncodedValue::getName).toList().equals(evsB.stream().map(EncodedValue::getName).toList()))
            throw new IllegalStateException("different encoded values");
        IntEncodedValue wayIdA = a.em.getIntEncodedValue("osm_way_id"), wayIdB = b.em.getIntEncodedValue("osm_way_id");

        Map<String, Integer> changesPerValue = new TreeMap<>();
        Map<String, Integer> transitions = new TreeMap<>();
        Map<String, Integer> networkEdges = new TreeMap<>();
        Set<Integer> changedWays = new TreeSet<>();
        int changedEdges = 0;
        try (PrintWriter out = new PrintWriter(args[2])) {
            out.println("edge\tway\tvalue\ta\tb");
            for (int id = 0; id < edges; id++) {
                EdgeIteratorState ea = a.storage.getEdgeIteratorState(id, Integer.MIN_VALUE);
                EdgeIteratorState eb = b.storage.getEdgeIteratorState(id, Integer.MIN_VALUE);
                int way = ea.get(wayIdA);
                if (ea.getBaseNode() != eb.getBaseNode() || ea.getAdjNode() != eb.getAdjNode() || way != eb.get(wayIdB)
                        || ea.getDistance() != eb.getDistance())
                    throw new IllegalStateException("edge " + id + " is not the same road in both graphs");
                boolean changed = false;
                for (int i = 0; i < evsA.size(); i++) {
                    String name = evsA.get(i).getName();
                    for (boolean reverse : new boolean[]{false, true}) {
                        if (reverse && !evsA.get(i).isStoreTwoDirections()) continue;
                        String va = value(evsA.get(i), reverse, ea.getFlags());
                        String vb = value(evsB.get(i), reverse, eb.getFlags());
                        if (name.endsWith("_network")) networkEdges.merge(name + " " + va + " -> " + vb, 1, Integer::sum);
                        if (va.equals(vb)) continue;
                        changed = true;
                        changesPerValue.merge(name, 1, Integer::sum);
                        transitions.merge(name + " " + va + " -> " + vb, 1, Integer::sum);
                        out.println(id + "\t" + way + "\t" + name + "\t" + va + "\t" + vb);
                    }
                }
                if (changed) {
                    changedEdges++;
                    changedWays.add(way);
                }
            }
        }
        System.out.println("nodes " + a.storage.getNodes() + ", edges " + edges + ", encoded values " + evsA.size());
        System.out.println("changed edges " + changedEdges + " on " + changedWays.size() + " ways");
        System.out.println("changes per value " + changesPerValue);
        System.out.println("transitions " + transitions);
        System.out.println("network on every edge " + networkEdges);

        long sizeA = 0, sizeB = 0;
        List<String> same = new ArrayList<>(), different = new ArrayList<>();
        for (String name : new TreeSet<>(Arrays.asList(new java.io.File(args[0]).list()))) {
            Path pa = Path.of(args[0], name), pb = Path.of(args[1], name);
            if (Files.isDirectory(pa)) continue;
            sizeA += Files.size(pa);
            sizeB += Files.size(pb);
            (Files.mismatch(pa, pb) == -1 ? same : different).add(name);
        }
        System.out.println("bytes " + sizeA + " and " + sizeB);
        System.out.println("identical files " + same);
        System.out.println("different files " + different);
    }
}
