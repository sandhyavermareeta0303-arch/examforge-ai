# API Examples

## Create a Course

```http
POST /api/courses
Content-Type: application/json

{
  "name": "Bachelor of Computer Applications",
  "code": "BCA",
  "description": "Three-year undergraduate computing program"
}
```

## Create a Subject

```http
POST /api/subjects
Content-Type: application/json

{
  "course_id": 1,
  "name": "Data Structures",
  "code": "DS",
  "description": "Core algorithms and data organization"
}
```

## Upload a Document

```http
POST /api/documents/upload
Content-Type: multipart/form-data

course_id=1
subject_id=1
file=@data-structures-question-bank.pdf
```

## Scan a Local Folder

```http
POST /api/documents/scan
Content-Type: application/json

{
  "course_id": 1,
  "subject_id": 1,
  "directory_path": "C:/Users/Manish/Documents/BCA/DataStructures",
  "recursive": true
}
```

## Fetch Documents Automatically

```http
POST /api/fetch-documents
Content-Type: application/json

{
  "course_id": 1,
  "subject_id": 1,
  "course_name": "Bachelor of Computer Applications",
  "subject_name": "Data Structures",
  "topic_keywords": ["stack", "queue", "tree"],
  "max_results": 3
}
```

## Generate Questions

```http
POST /api/generate-questions
Content-Type: application/json

{
  "course_id": 1,
  "subject_id": 1,
  "topic": "Binary Trees",
  "difficulty": "medium",
  "mcq_count": 5,
  "short_count": 3,
  "long_count": 2
}
```

## Generate Paper

```http
POST /api/generate-paper
Content-Type: application/json

{
  "course_id": 1,
  "subject_id": 1,
  "topic": "Binary Trees",
  "difficulty": "hard",
  "title": "Binary Trees Midterm Practice Paper",
  "instructions": "Attempt all sections. Show reasoning where needed.",
  "mcq_count": 10,
  "short_count": 5,
  "long_count": 3
}
```

## Sample Generate Paper Response

```json
{
  "paper": {
    "id": 7,
    "course_id": 1,
    "subject_id": 1,
    "title": "Binary Trees Midterm Practice Paper",
    "slug": "binary-trees-midterm-practice-paper",
    "output_path": "backend/storage/generated/binary-trees-midterm-practice-paper.pdf",
    "prompt_payload": {
      "topic": "Binary Trees",
      "difficulty": "hard"
    },
    "output_payload": {
      "title": "Binary Trees Midterm Practice Paper",
      "instructions": "Attempt all sections. Show reasoning where needed.",
      "sections": []
    },
    "created_at": "2026-03-28T11:00:00Z"
  },
  "download_url": "/api/generated-papers/7/download"
}
```
