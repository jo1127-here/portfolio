# Mapping Topics in a University Bulletin

Explore passages from the 2023–24 Duke Kunshan University undergraduate bulletin in the [interactive lab](interactive-visualization/index.html). It includes a UMAP map, a topic-by-section matrix, and passage-level nearest neighbors.

- [Analysis script](interactive-visualization/extract_and_analyze_university_bulletin_topics.py) extracts the bundled PDF, embeds passages with MiniLM, clusters them with K-means, and builds the lab.
- [Analyzed passages CSV](interactive-visualization/full_corpus/university_bulletin_passage_topics_and_coordinates.csv) and [analysis JSON](interactive-visualization/full_corpus/university_bulletin_topic_analysis.json) contain the saved results.

To rebuild, install `pymupdf numpy scikit-learn umap-learn tokenizers onnxruntime` and run `python interactive-visualization/extract_and_analyze_university_bulletin_topics.py` from this directory. The script downloads model weights on the first run. The interactive page uses the bundled D3.js library.

## Question, workflow, and contribution

How does the bulletin's formal organization compare with themes that recur across its contents? I extracted passages from the course PDF, embedded them with MiniLM, clustered them with K-means, and connected the UMAP overview to passage search, nearest-neighbor details, and a topic-by-section matrix.

## Data availability and limitations

The input is the 2023–24 Duke Kunshan University undergraduate bulletin PDF included with the project, together with derived passage-level coordinates and topic assignments. The original publisher download URL was not recorded. Topic names summarize model-generated clusters, and distances in the two-dimensional projection are approximate. The lab computes nearest neighbors in the original embedding space.
