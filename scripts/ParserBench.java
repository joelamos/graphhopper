import com.graphhopper.reader.ReaderRelation;
import com.graphhopper.routing.ev.*;
import com.graphhopper.routing.util.*;
import com.graphhopper.routing.util.parsers.*;
import com.graphhopper.storage.IntsRef;

import java.util.*;

/**
 * Time per relation member in OSMParsers#handleRelationTags with the bike, mtb and foot network parsers. OSMReader calls
 * it once for every way in every type=route relation, so ordinary values matter most.
 *
 * usage: java -cp graphhopper-web.jar ParserBench.java label
 */
public class ParserBench {
    public static void main(String[] args) {
        var bike = RouteNetwork.create(BikeNetwork.KEY);
        var mtb = RouteNetwork.create(MtbNetwork.KEY);
        var foot = RouteNetwork.create(FootNetwork.KEY);
        EncodingManager.start().add(bike).add(mtb).add(foot).build();
        OSMParsers parsers = new OSMParsers()
                .addRelationTagParser(c -> new OSMBikeNetworkTagParser(bike, c, "bicycle"))
                .addRelationTagParser(c -> new OSMBikeNetworkTagParser(mtb, c, "mtb"))
                .addRelationTagParser(c -> new OSMFootNetworkTagParser(foot, c));
        String[][] tags = {{"bus", "Local"}, {"bicycle", "rcn"}, {"hiking", "lwn"}, {"bicycle;foot", "rcn;rwn"}};
        int n = 5_000_000;
        long sink = 0;
        for (int round = 0; round < 12; round++)
            for (String[] t : tags) {
                ReaderRelation r = new ReaderRelation(1);
                r.setTag("type", "route");
                r.setTag("route", new String(t[0]));
                r.setTag("network", new String(t[1]));
                IntsRef flags = parsers.createRelationFlags();
                long start = System.nanoTime();
                for (int i = 0; i < n; i++) {
                    flags.ints[0] = i & 1 ^ i & 1;
                    parsers.handleRelationTags(r, flags);
                    sink += flags.ints[0];
                }
                if (round >= 5)
                    System.out.printf(Locale.ROOT, "%s\t%s/%s\t%.2f%n", args[0], t[0], t[1], (System.nanoTime() - start) / (double) n);
            }
        if (sink == 42) System.out.println();
    }
}
