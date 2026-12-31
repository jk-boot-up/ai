package course.answersfromdocuments;

import java.util.List;
import java.util.stream.Collectors;
import org.springframework.ai.chat.client.ChatClientRequest;
import org.springframework.ai.chat.client.ChatClientResponse;
import org.springframework.ai.chat.client.advisor.api.AdvisorChain;
import org.springframework.ai.chat.client.advisor.api.BaseAdvisor;
import org.springframework.ai.chat.client.advisor.vectorstore.QuestionAnswerAdvisor;
import org.springframework.ai.document.Document;
import org.springframework.ai.vectorstore.SearchRequest;
import org.springframework.ai.vectorstore.VectorStore;

/** A helper at the door: before each call it looks up the pages, and adds them to the rules. */
record PagesNextToRules(VectorStore store, SearchRequest near) implements BaseAdvisor {

    @Override
    public ChatClientRequest before(ChatClientRequest request, AdvisorChain chain) {
        var search = SearchRequest.from(near).query(request.prompt().getUserMessage().getText());
        if (request.context().get(QuestionAnswerAdvisor.FILTER_EXPRESSION) instanceof String filter) {
            search.filterExpression(filter);                              // the rights count while searching
        }
        List<Document> pages = store.similaritySearch(search.build());
        String text = pages.stream().map(Document::getText).collect(Collectors.joining("\n"));
        return request.mutate()
                .prompt(request.prompt().augmentSystemMessage(rules -> rules.mutate().text(rules.getText() + "\n\n" + text).build()))
                .context(QuestionAnswerAdvisor.RETRIEVED_DOCUMENTS, pages).build();
    }

    @Override
    public ChatClientResponse after(ChatClientResponse response, AdvisorChain chain) {
        return response;
    }

    @Override
    public int getOrder() {
        return 0;
    }
}
