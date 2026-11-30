
from app.aws import embed
from app.demo_context import principal
from app.vector import index, namespace

p = principal()

question = "What is the annual leave entitlement mentioned in the HR policy?"

vector = embed(question)

print("\nPrincipal:")
print("Tenant:", p.tenant)
print("Subject:", p.subject)
print("Groups:", p.groups)

print("\nPinecone namespace:", namespace(p.tenant))

print("\nIndex statistics:")
print(index().describe_index_stats())

# First search: WITHOUT ACL filter
print("\n========== UNFILTERED SEARCH ==========")

result = index().query(
    vector=vector,
    top_k=5,
    include_metadata=True,
    namespace=namespace(p.tenant)
)

for match in result.matches:
    metadata = match.metadata or {}

    print("\nScore:", match.score)
    print("Document:", metadata.get("title"))
    print("Document ID:", metadata.get("document_id"))
    print("Owner:", metadata.get("owner_sub"))
    print("Groups:", metadata.get("allowed_groups"))
    print("Text:", str(metadata.get("text", ""))[:250])


# Second search: WITH your existing ACL filter
print("\n========== FILTERED SEARCH ==========")

acl = {
    "$or": [
        {"allowed_groups": {"$in": list(p.groups)}},
        {"owner_sub": {"$eq": p.subject}}
    ]
}

filtered = index().query(
    vector=vector,
    top_k=5,
    include_metadata=True,
    namespace=namespace(p.tenant),
    filter=acl
)

for match in filtered.matches:
    print("Score:", match.score)
    print("Document:", (match.metadata or {}).get("title"))
