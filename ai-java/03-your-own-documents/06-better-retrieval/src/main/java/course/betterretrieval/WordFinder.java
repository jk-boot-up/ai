package course.betterretrieval;

import java.io.IOException;
import java.io.UncheckedIOException;
import java.util.ArrayList;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Locale;
import java.util.Set;
import org.apache.lucene.analysis.standard.StandardAnalyzer;
import org.apache.lucene.document.Document;
import org.apache.lucene.document.Field;
import org.apache.lucene.document.StoredField;
import org.apache.lucene.document.TextField;
import org.apache.lucene.index.DirectoryReader;
import org.apache.lucene.index.IndexWriter;
import org.apache.lucene.index.IndexWriterConfig;
import org.apache.lucene.index.Term;
import org.apache.lucene.search.BooleanClause;
import org.apache.lucene.search.BooleanQuery;
import org.apache.lucene.search.IndexSearcher;
import org.apache.lucene.search.TermQuery;
import org.apache.lucene.store.ByteBuffersDirectory;

/** Searches for words with Lucene. Rare words count much more than frequent ones. */
public class WordFinder implements Finder {

    /** Small words that are everywhere, and say nothing about the subject. */
    private static final Set<String> SMALL = Set.of("", "a", "the", "of", "for", "to", "it", "is", "in", "i", "my", "me", "do", "does", "can", "how", "what", "when", "who", "will", "be", "have", "no", "not", "and");

    private final IndexSearcher searcher;

    public WordFinder(List<String> pages) throws IOException {
        var folder = new ByteBuffersDirectory();                         // only in memory
        try (var writer = new IndexWriter(folder, new IndexWriterConfig(new StandardAnalyzer()))) {
            for (int i = 0; i < pages.size(); i++) {
                var page = new Document();
                page.add(new TextField("text", pages.get(i), Field.Store.NO));
                page.add(new StoredField("number", i));
                writer.addDocument(page);
            }
        }
        searcher = new IndexSearcher(DirectoryReader.open(folder));
    }

    @Override
    public List<Integer> find(String question, int count) {
        var words = new LinkedHashSet<>(List.of(question.toLowerCase(Locale.ROOT).split("[^a-z0-9]+")));
        var query = new BooleanQuery.Builder();
        words.removeAll(SMALL);
        words.forEach(w -> query.add(new TermQuery(new Term("text", w)), BooleanClause.Occur.SHOULD));
        try {
            var numbers = new ArrayList<Integer>();
            for (var hit : searcher.search(query.build(), count).scoreDocs) {
                numbers.add(searcher.storedFields().document(hit.doc).getField("number").numericValue().intValue());
            }
            return numbers;
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        }
    }
}
