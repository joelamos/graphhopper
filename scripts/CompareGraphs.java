import com.graphhopper.routing.ev.*;
import com.graphhopper.routing.util.*;
import com.graphhopper.storage.*;
import com.graphhopper.util.*;

import java.io.PrintWriter;
import java.util.*;

/**
 * Compares two GraphHopper graphs edge by edge: end nodes, distance, geometry, name, and every encoded value in both
 * directions.
 *
 * usage: java -cp graphhopper-web.jar CompareGraphs.java first-graph second-graph [changed-edges.tsv]
 */
public class CompareGraphs {
    record Loaded(EncodingManager em, BaseGraph graph) {
    }

    static Loaded load(String location) {
        GHDirectory dir = new GHDirectory(location, DAType.MMAP).setReadOnly(true);
        StorableProperties props = new StorableProperties(dir);
        if (!props.loadExisting()) throw new IllegalStateException("cannot load " + location);
        EncodingManager em = EncodingManager.fromProperties(props);
        BaseGraph graph = new BaseGraph.Builder(em).setDir(dir)
                .set3D(Boolean.parseBoolean(props.get("graph.elevation.has_elevation").isEmpty() ? "true" : props.get("graph.elevation.has_elevation")))
                .withTurnCosts(em.needsTurnCostsSupport()).build();
        graph.loadExisting();
        return new Loaded(em, graph);
    }

    static String value(EncodedValue ev, EdgeIteratorState e, boolean reverse) {
        if (ev instanceof EnumEncodedValue<?> x) return String.valueOf(reverse ? e.getReverse(x) : e.get(x));
        if (ev instanceof StringEncodedValue x) return reverse ? e.getReverse(x) : e.get(x);
        if (ev instanceof DecimalEncodedValue x) return String.valueOf(reverse ? e.getReverse(x) : e.get(x));
        if (ev instanceof BooleanEncodedValue x) return String.valueOf(reverse ? e.getReverse(x) : e.get(x));
        if (ev instanceof IntEncodedValue x) return String.valueOf(reverse ? e.getReverse(x) : e.get(x));
        throw new IllegalStateException(ev.getClass().toString());
    }

    public static void main(String[] args) throws Exception {
        Loaded a = load(args[0]), b = load(args[1]);
        List<EncodedValue> evs = a.em.getEncodedValues().stream().sorted(Comparator.comparing(EncodedValue::getName)).toList();
        if (!evs.stream().map(EncodedValue::getName).toList().equals(b.em.getEncodedValues().stream().map(EncodedValue::getName).sorted().toList()))
            throw new IllegalStateException("different encoded values");
        System.out.println("nodes " + a.graph.getNodes() + " / " + b.graph.getNodes() + ", edges " + a.graph.getEdges() + " / " + b.graph.getEdges());
        if (a.graph.getNodes() != b.graph.getNodes() || a.graph.getEdges() != b.graph.getEdges())
            throw new IllegalStateException("different topology");
        IntEncodedValue wayId = a.em.getIntEncodedValue(OSMWayID.KEY);
        Map<String, long[]> changes = new TreeMap<>();
        Map<String, Long> histogram = new TreeMap<>();
        long topology = 0, changedEdges = 0, valuesCompared = 0;
        PrintWriter out = args.length > 2 ? new PrintWriter(args[2]) : null;
        AllEdgesIterator i = a.graph.getAllEdges(), j = b.graph.getAllEdges();
        while (i.next() & j.next()) {
            if (i.getEdge() != j.getEdge() || i.getBaseNode() != j.getBaseNode() || i.getAdjNode() != j.getAdjNode()
                    || i.getDistance() != j.getDistance() || !Objects.equals(i.getName(), j.getName())
                    || !i.fetchWayGeometry(FetchMode.ALL).equals(j.fetchWayGeometry(FetchMode.ALL)))
                topology++;
            StringBuilder diff = new StringBuilder();
            for (EncodedValue ev : evs)
                for (int dir = 0; dir < (ev.isStoreTwoDirections() ? 2 : 1); dir++) {
                    String x = value(ev, i, dir == 1), y = value(b.em.getEncodedValue(ev.getName(), EncodedValue.class), j, dir == 1);
                    valuesCompared++;
                    if (ev.getName().endsWith("_network"))
                        histogram.merge(ev.getName() + " " + x + " (first)", 1L, Long::sum);
                    if (!x.equals(y)) {
                        long[] c = changes.computeIfAbsent(ev.getName() + " " + x + " -> " + y, k -> new long[2]);
                        c[0]++;
                        c[1] += Math.round(i.getDistance());
                        diff.append('\t').append(ev.getName()).append('=').append(x).append("->").append(y);
                    }
                }
            if (diff.length() > 0) {
                changedEdges++;
                if (out != null) out.println(i.get(wayId) + "\t" + Math.round(i.getDistance()) + diff);
            }
        }
        if (out != null) out.close();
        System.out.println("encoded values per edge: " + evs.size() + ", values compared: " + valuesCompared);
        System.out.println("edges with different nodes, distance, geometry or name: " + topology);
        histogram.forEach((k, v) -> System.out.println("  " + k + ": " + v));
        System.out.println("edges with a different encoded value: " + changedEdges);
        changes.forEach((k, v) -> System.out.printf(Locale.ROOT, "  %s: %d edges, %.1f km%n", k, v[0], v[1] / 1000.0));
    }
}
