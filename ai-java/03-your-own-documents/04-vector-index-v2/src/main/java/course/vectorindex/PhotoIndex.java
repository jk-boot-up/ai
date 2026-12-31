package course.vectorindex;

import java.io.IOException;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import org.apache.lucene.document.Document;
import org.apache.lucene.document.Field;
import org.apache.lucene.document.KnnFloatVectorField;
import org.apache.lucene.document.StoredField;
import org.apache.lucene.document.StringField;
import org.apache.lucene.index.DirectoryReader;
import org.apache.lucene.index.IndexWriter;
import org.apache.lucene.index.IndexWriterConfig;
import org.apache.lucene.index.Term;
import org.apache.lucene.index.VectorSimilarityFunction;
import org.apache.lucene.search.IndexSearcher;
import org.apache.lucene.search.KnnFloatVectorQuery;
import org.apache.lucene.search.ScoreDoc;
import org.apache.lucene.search.TermQuery;
import org.apache.lucene.store.FSDirectory;

/** The photos in an index of Lucene, in a folder on the disk. */
public class PhotoIndex implements AutoCloseable {

    private final FSDirectory folder;
    private final DirectoryReader reader;
    private final IndexSearcher searcher;

    private PhotoIndex(Path path) throws IOException {
        folder = FSDirectory.open(path);
        reader = DirectoryReader.open(folder);
        searcher = new IndexSearcher(reader);
    }

    /** Writes every photo with its number, its country and its place on the map. */
    public static void write(Path path, float[][] places, String[] countries) throws IOException {
        try (var folder = FSDirectory.open(path); var writer = new IndexWriter(folder, new IndexWriterConfig())) {
            for (int i = 0; i < places.length; i++) {
                var photo = new Document();
                photo.add(new StoredField("number", i));
                photo.add(new StringField("country", countries[i], Field.Store.NO));
                photo.add(new KnnFloatVectorField("place", places[i], VectorSimilarityFunction.DOT_PRODUCT));
                writer.addDocument(photo);
            }
            writer.forceMerge(1);
        }
    }

    public static PhotoIndex open(Path path) throws IOException {
        return new PhotoIndex(path);
    }

    /** The numbers of the nearest photos. With a larger effort, fewer are missed. */
    public List<Integer> search(float[] place, int count, int effort) throws IOException {
        return numbers(new KnnFloatVectorQuery("place", place, effort), count);
    }

    /** The same, but only among the photos of one country. */
    public List<Integer> search(float[] place, int count, int effort, String country) throws IOException {
        return numbers(new KnnFloatVectorQuery("place", place, effort, new TermQuery(new Term("country", country))), count);
    }

    private List<Integer> numbers(KnnFloatVectorQuery query, int count) throws IOException {
        var numbers = new ArrayList<Integer>();
        var stored = searcher.storedFields();
        for (ScoreDoc hit : searcher.search(query, count).scoreDocs) {
            numbers.add(stored.document(hit.doc).getField("number").numericValue().intValue());
        }
        return numbers;
    }

    @Override
    public void close() throws IOException {
        reader.close();
        folder.close();
    }
}
