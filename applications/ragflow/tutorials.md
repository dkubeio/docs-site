# Workflows

These walkthroughs chain together the tasks described in [Using models on DKubeX](./models.md), [Knowledge bases](./knowledge-bases.md) and [Chat](./chat.md) into end-to-end scenarios. Each one is based on a RAGFlow use case from ragflow.io, adapted to RAGFlow on DKubeX.

Before you start either walkthrough, set up your models: add the built-in **DKubeX** provider on the **Model providers** page and choose your default chat and embedding models. The models you can pick are the ones deployed in ModelStudio. See [Using models on DKubeX](./models.md).

## Answer questions about internal policies

Build a chat assistant that answers employees' questions about travel approval and expense rules from your current policy documents, and cites the policy each answer comes from. This walkthrough is based on the ragflow.io use case [Answer questions about internal policies](https://ragflow.io/docs/use_cases#answer-questions-about-internal-policies).

### Prepare your documents

Gather the documents the assistant should answer from, for example:

- the current travel policy
- the expense reimbursement rules
- any exceptions that apply to particular departments or teams

Leave out old versions of a policy. If you must keep more than one version, make clear in each document which group or period it applies to.

### Build the assistant

1. Create a dataset named `Travel policies`.
2. On its **Configuration** page, choose the **General** chunking method and your embedding model.
3. Upload your policy documents and parse them.
4. Click each parsed file to open its **Chunk** page. Check that the approval rules and the department exceptions appear in the chunks.
5. On the **Retrieval testing** page, enter a question about one of the exceptions in **Test text** and click **Testing**. Check that both the general rule and the exception come back.
6. Click the **Chat** tab, then **Create an assistant**.
7. Under **Assistant settings**:
   - Set **Assistant name** to `Travel policy assistant`.
   - Select the `Travel policies` dataset under **Datasets**.
   - Keep **Show quote** enabled, so every answer shows the policy text it is based on.
   - In **Empty response**, enter a reply for questions the policies don't cover, for example: `No relevant policy was found. Please contact the policy owner.`
8. Under **Prompt settings**, add to the **System** prompt that the assistant must cite its sources, name any exception that applies, and say so when the documents don't answer the question. Keep the `{knowledge}` variable in the prompt.
9. Under **Model settings**, pick your chat model and keep the **Precise** creativity preset.
10. Save the assistant.

### Check the answers

Before you ask anything, set the thinking mode in the message box to **Naive**. The **Empty response** reply only works in **Naive** mode.

Ask the assistant at least four kinds of question:

- a general approval rule, for example who approves international travel
- a rule that has a department exception
- what you need to submit to claim a hotel expense
- something the policies don't cover, for example holiday costs

For each answer, open the citations and check that the quoted text supports it. The assistant is ready when it:

- answers the questions the policies cover
- applies the department exception where it applies
- cites its sources
- gives your **Empty response** reply, rather than an invented answer, for the question the policies don't cover

Exceptions are the rules an assistant is most likely to miss. If one is missed, rerun the retrieval test and check that the exception's chunk comes back alongside the general rule.

### Keep it current

When a policy changes, remove the old version from the dataset, upload and parse the new one, and ask the affected questions again.

## Compare research papers across documents

Build a chat assistant that compares several research papers on their methods, evaluation conditions, results and limitations, with a citation for each point. This walkthrough is based on the ragflow.io use case [Investigate research questions across documents](https://ragflow.io/docs/use_cases#investigate-research-questions-across-documents).

:::{note}
The ragflow.io version of this use case turns on an agentic retrieval mode with a separate decision model. RAGFlow on DKubeX does not offer that mode, so the steps below use a standard chat assistant.
:::

### Prepare your papers

Pick three papers whose text is readable and whose titles are clear. Each should include its experimental results and its limitations.

Before you start, write down one method and one limitation from each paper. You will use these notes to check the assistant's answers.

### Build the assistant

1. Create a dataset named `Research comparison`.
2. On its **Configuration** page, choose a chunking method and your embedding model. **General** works for a first test; see [Select a chunking method](./knowledge-bases.md#select-a-chunking-method) for the other templates. Keep the **DeepDoc** PDF parser so tables and page layout are recognised.
3. Upload the three papers and parse them.
4. Click each parsed paper to open its **Chunk** page. Check that its equations, tables and experiment conditions are readable. If they are not, try another PDF parser and parse the paper again.
5. On the **Retrieval testing** page, ask a question about each paper in **Test text** and click **Testing**. Check that chunks from the right paper come back.
6. Click the **Chat** tab, then **Create an assistant**.
7. Under **Assistant settings**, name the assistant, select the `Research comparison` dataset under **Datasets**, and keep **Show quote** enabled.
8. Under **Model settings**, pick your chat model.
9. Save the assistant.

### Ask the comparison question

Ask one question that names all three papers and says exactly what to compare. For example, replacing the titles in brackets with your own:

```text
Compare [Paper A], [Paper B] and [Paper C]. For each paper, give its method,
the data and conditions it was evaluated on, its reported results and its
limitations. Put this in a table with the columns Paper, Method, Evaluation
conditions, Reported results, Limitations and Sources, with a citation for
each cell. Then explain which results can fairly be compared, and list
anything the papers do not report.
```

### Check the answers

- The table has all six columns and covers all three papers.
- Each paper's method and limitation match your notes.
- Each citation opens a passage that supports the cell it is attached to.
- Results are compared only where the papers use comparable data and metrics.

Then ask a narrower follow-up question, such as one detail from a single paper. Check that the assistant says when the papers don't report something, rather than inventing it.

If an important section of a paper is missing from the answers, check its chunks and rerun the retrieval test before you change the prompt.

### Add more papers

When you add papers to the dataset, parse them, ask a comparison question again, and check that the new papers' evidence appears in the answer.
