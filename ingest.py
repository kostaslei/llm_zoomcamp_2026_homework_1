from gitsource import GithubRepositoryDataReader
from minsearch import Index
from gitsource import chunk_documents

class IngestHelper:

    def __init__(self):
        self.documents = []
        self.index = Index(
            text_fields=["content"],
            keyword_fields=["filename"]
        )
    
    def get_documents(self):
        
        reader = GithubRepositoryDataReader(
            repo_owner="DataTalksClub",
            repo_name="llm-zoomcamp",
            commit_id="8c1834d",
            allowed_extensions={"md"},
            filename_filter=lambda path: "/lessons/" in path,
        )

        files = reader.read()
        
        for file in files:
            doc = file.parse()
            self.documents.append(doc)

        return self.documents

    def build_index(self, documents=None):
        if documents == None:
            documents = self.documents
        self.index.fit(documents)
        return self.index

    def chunk(self):
        return chunk_documents(self.documents, size=2000, step=1000)