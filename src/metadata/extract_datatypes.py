from src.extract.models_column_context import ColumnContext
from src.metadata.models_datatype import DatatypeMetadata

ALLOWED_DATATYPES = {
    "Text",
    "Numeric",
    "Boolean",
    "BinaryFile",
    "DateTime",
}


def extract_datatypes(
    contexts: list[ColumnContext],
) -> list[DatatypeMetadata]:

    results = []

    for context in contexts:
        inferred_datatypes = context.column_profile.inferred_datatypes

        if inferred_datatypes:
            datatype = inferred_datatypes[0]
        else:
            datatype = "Text"

        if datatype not in ALLOWED_DATATYPES:
            datatype = "Text"

        results.append(
            DatatypeMetadata(
                column_name=context.column_profile.column_name,
                datatype=datatype,
            )
        )

    return results
