import com.graphhopper.reader.*;
import com.graphhopper.routing.ev.*;
import com.graphhopper.routing.util.EncodingManager;
import com.graphhopper.routing.util.parsers.*;
import com.graphhopper.storage.IntsRef;

import java.nio.file.*;
import java.util.*;

/**
 * Runs the two network parsers on their own. Put the graphhopper-core jar to test on the class path.
 * <pre>
 * ParserCheck list               the networks for every ordered combination of up to three values per tag
 * ParserCheck separate           the same combinations, each split into the equivalent single-value relations
 * ParserCheck time relations.tsv replays every way membership of the route relations in an extract
 * </pre>
 * The output of "separate" with the upstream jar has to equal the output of "list" with the patched jar.
 */
public class ParserCheck {
    static final List<String> ROUTES = List.of("bicycle", "mtb", "foot", "hiking", "ferry", "inline_skates", "horse", "bicycle_road");
    static final List<String> NETWORKS = List.of("icn", "ncn", "rcn", "lcn", "mtb", "deprecated", "iwn", "nwn", "rwn", "lwn", "unknown");
    static final Set<String> CYCLING = Set.of("icn", "ncn", "rcn", "lcn", "mtb", "deprecated");
    static final Set<String> WALKING = Set.of("iwn", "nwn", "rwn", "lwn");

    static final OSMBikeNetworkTagParser bike = new OSMBikeNetworkTagParser();
    static final OSMFootNetworkTagParser foot = new OSMFootNetworkTagParser();
    static final EncodingManager em = new EncodingManager.Builder().addRelationTagParser(bike).addRelationTagParser(foot).build();
    static final EnumEncodedValue<RouteNetwork> bikeEnc = em.getEnumEncodedValue(BikeNetwork.KEY, RouteNetwork.class);
    static final EnumEncodedValue<RouteNetwork> footEnc = em.getEnumEncodedValue(FootNetwork.KEY, RouteNetwork.class);

    static ReaderRelation relation(String route, String network) {
        ReaderRelation r = new ReaderRelation(1);
        r.setTag("type", "route");
        if (route != null) r.setTag("route", route);
        if (network != null) r.setTag("network", network);
        return r;
    }

    static String networks(List<ReaderRelation> relations) {
        IntsRef flags = em.createRelationFlags();
        for (ReaderRelation r : relations) em.handleRelationTags(r, flags);
        IntsRef edge = em.createEdgeFlags();
        ReaderWay way = new ReaderWay(1);
        bike.handleWayTags(edge, way, false, flags);
        foot.handleWayTags(edge, way, false, flags);
        return bikeEnc.getEnum(false, edge) + " " + footEnc.getEnum(false, edge);
    }

    static List<List<String>> combinations(List<String> values, int max) {
        List<List<String>> all = new ArrayList<>(), last = List.of(List.of());
        all.addAll(last);
        for (int length = 1; length <= max; length++) {
            List<List<String>> next = new ArrayList<>();
            for (List<String> prefix : last)
                for (String value : values) {
                    List<String> combination = new ArrayList<>(prefix);
                    combination.add(value);
                    next.add(combination);
                }
            all.addAll(next);
            last = next;
        }
        return all;
    }

    public static void main(String[] args) throws Exception {
        if (args[0].equals("time")) {
            time(args[1]);
            return;
        }
        StringBuilder out = new StringBuilder();
        for (List<String> routes : combinations(ROUTES, 3))
            for (List<String> networks : combinations(NETWORKS, 3)) {
                if (routes.isEmpty()) continue;
                List<ReaderRelation> relations = new ArrayList<>();
                if (args[0].equals("list"))
                    relations.add(relation(String.join(";", routes), networks.isEmpty() ? null : String.join(";", networks)));
                else
                    for (String route : routes) {
                        Set<String> own = switch (route) {
                            case "bicycle" -> CYCLING;
                            case "foot", "hiking" -> WALKING;
                            default -> Set.of();
                        };
                        List<String> ownNetworks = networks.stream().filter(own::contains).toList();
                        if (ownNetworks.isEmpty()) relations.add(relation(route, null));
                        for (String network : ownNetworks) relations.add(relation(route, network));
                    }
                out.append(String.join(";", routes)).append(' ').append(String.join(";", networks)).append(" -> ")
                        .append(networks(relations)).append('\n');
            }
        System.out.print(out);
    }

    static void time(String file) throws Exception {
        List<ReaderRelation> relations = new ArrayList<>();
        List<Integer> members = new ArrayList<>();
        long calls = 0;
        for (String line : Files.readAllLines(Path.of(file))) {
            String[] f = line.split("\t", -1);
            relations.add(relation(f[0].isEmpty() ? null : f[0], f[1].isEmpty() ? null : f[1]));
            members.add(Integer.parseInt(f[2]));
            calls += members.getLast();
        }
        IntsRef flags = em.createRelationFlags();
        double[] ms = new double[200];
        for (int round = 0; round < 300; round++) {
            long start = System.nanoTime();
            for (int i = 0; i < relations.size(); i++)
                for (int m = members.get(i); m > 0; m--) {
                    flags.ints[0] = 0;
                    em.handleRelationTags(relations.get(i), flags);
                }
            if (round >= 100) ms[round - 100] = (System.nanoTime() - start) / 1e6;
        }
        Arrays.sort(ms);
        System.out.printf(Locale.ROOT, "%d relations, %d way memberships: median %.2f ms (5th to 95th percentile %.2f to %.2f), %.0f ns per membership%n",
                relations.size(), calls, ms[100], ms[10], ms[190], ms[100] * 1e6 / calls);
    }
}
