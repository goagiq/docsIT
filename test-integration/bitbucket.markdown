# 



## Overview



## Functions

### authenticate

None

**Signature:**
```python
def authenticate (self)
```

**Parameters:**
- `self` (None): 

**Returns:**
None

**Example:**
```python

```

---
### get_repository

None

**Signature:**
```python
def get_repository (self, namespace, name)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 

**Returns:**
None

**Example:**
```python

```

---
### list_repositories

None

**Signature:**
```python
def list_repositories (self, namespace, visibility, search, page = 1, per_page = 20)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `visibility` (None): 
- `search` (None): 
- `page` (None): 
- `per_page` (None): 

**Returns:**
None

**Example:**
```python

```

---
### get_user

None

**Signature:**
```python
def get_user (self, username)
```

**Parameters:**
- `self` (None): 
- `username` (None): 

**Returns:**
None

**Example:**
```python

```

---
### list_merge_requests

None

**Signature:**
```python
def list_merge_requests (self, namespace, name, state, author, labels, page = 1, per_page = 20)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 
- `state` (None): 
- `author` (None): 
- `labels` (None): 
- `page` (None): 
- `per_page` (None): 

**Returns:**
None

**Example:**
```python

```

---
### list_issues

None

**Signature:**
```python
def list_issues (self, namespace, name, state, author, assignee, labels, milestone, page = 1, per_page = 20)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 
- `state` (None): 
- `author` (None): 
- `assignee` (None): 
- `labels` (None): 
- `milestone` (None): 
- `page` (None): 
- `per_page` (None): 

**Returns:**
None

**Example:**
```python

```

---
### create_merge_request

None

**Signature:**
```python
def create_merge_request (self, namespace, name, title, description, source_branch, target_branch, assignees, reviewers, labels)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 
- `title` (None): 
- `description` (None): 
- `source_branch` (None): 
- `target_branch` (None): 
- `assignees` (None): 
- `reviewers` (None): 
- `labels` (None): 

**Returns:**
None

**Example:**
```python

```

---
### create_issue

None

**Signature:**
```python
def create_issue (self, namespace, name, title, description, assignees, labels, milestone)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 
- `title` (None): 
- `description` (None): 
- `assignees` (None): 
- `labels` (None): 
- `milestone` (None): 

**Returns:**
None

**Example:**
```python

```

---
### get_file_content

None

**Signature:**
```python
def get_file_content (self, namespace, name, file_path, ref)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 
- `file_path` (None): 
- `ref` (None): 

**Returns:**
None

**Example:**
```python

```

---
### create_or_update_file

None

**Signature:**
```python
def create_or_update_file (self, namespace, name, file_path, content, message, branch, author_name, author_email)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 
- `file_path` (None): 
- `content` (None): 
- `message` (None): 
- `branch` (None): 
- `author_name` (None): 
- `author_email` (None): 

**Returns:**
None

**Example:**
```python

```

---
### delete_file

None

**Signature:**
```python
def delete_file (self, namespace, name, file_path, message, branch, author_name, author_email)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 
- `file_path` (None): 
- `message` (None): 
- `branch` (None): 
- `author_name` (None): 
- `author_email` (None): 

**Returns:**
None

**Example:**
```python

```

---
### get_webhook_url

None

**Signature:**
```python
def get_webhook_url (self, namespace, name)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 

**Returns:**
None

**Example:**
```python

```

---
### create_webhook

None

**Signature:**
```python
def create_webhook (self, namespace, name, url, events, secret, active = True)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 
- `url` (None): 
- `events` (None): 
- `secret` (None): 
- `active` (None): 

**Returns:**
None

**Example:**
```python

```

---
### authenticate

None

**Signature:**
```python
def authenticate (self)
```

**Parameters:**
- `self` (None): 

**Returns:**
None

**Example:**
```python

```

---
### get_repository

None

**Signature:**
```python
def get_repository (self, namespace, name)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 

**Returns:**
None

**Example:**
```python

```

---
### list_repositories

None

**Signature:**
```python
def list_repositories (self, namespace, visibility, search, page = 1, per_page = 20)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `visibility` (None): 
- `search` (None): 
- `page` (None): 
- `per_page` (None): 

**Returns:**
None

**Example:**
```python

```

---
### get_user

None

**Signature:**
```python
def get_user (self, username)
```

**Parameters:**
- `self` (None): 
- `username` (None): 

**Returns:**
None

**Example:**
```python

```

---
### list_merge_requests

None

**Signature:**
```python
def list_merge_requests (self, namespace, name, state, author, labels, page = 1, per_page = 20)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 
- `state` (None): 
- `author` (None): 
- `labels` (None): 
- `page` (None): 
- `per_page` (None): 

**Returns:**
None

**Example:**
```python

```

---
### list_issues

None

**Signature:**
```python
def list_issues (self, namespace, name, state, author, assignee, labels, milestone, page = 1, per_page = 20)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 
- `state` (None): 
- `author` (None): 
- `assignee` (None): 
- `labels` (None): 
- `milestone` (None): 
- `page` (None): 
- `per_page` (None): 

**Returns:**
None

**Example:**
```python

```

---
### create_merge_request

None

**Signature:**
```python
def create_merge_request (self, namespace, name, title, description, source_branch, target_branch, assignees, reviewers, labels)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 
- `title` (None): 
- `description` (None): 
- `source_branch` (None): 
- `target_branch` (None): 
- `assignees` (None): 
- `reviewers` (None): 
- `labels` (None): 

**Returns:**
None

**Example:**
```python

```

---
### create_issue

None

**Signature:**
```python
def create_issue (self, namespace, name, title, description, assignees, labels, milestone)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 
- `title` (None): 
- `description` (None): 
- `assignees` (None): 
- `labels` (None): 
- `milestone` (None): 

**Returns:**
None

**Example:**
```python

```

---
### get_file_content

None

**Signature:**
```python
def get_file_content (self, namespace, name, file_path, ref)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 
- `file_path` (None): 
- `ref` (None): 

**Returns:**
None

**Example:**
```python

```

---
### create_or_update_file

None

**Signature:**
```python
def create_or_update_file (self, namespace, name, file_path, content, message, branch, author_name, author_email)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 
- `file_path` (None): 
- `content` (None): 
- `message` (None): 
- `branch` (None): 
- `author_name` (None): 
- `author_email` (None): 

**Returns:**
None

**Example:**
```python

```

---
### delete_file

None

**Signature:**
```python
def delete_file (self, namespace, name, file_path, message, branch, author_name, author_email)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 
- `file_path` (None): 
- `message` (None): 
- `branch` (None): 
- `author_name` (None): 
- `author_email` (None): 

**Returns:**
None

**Example:**
```python

```

---
### get_webhook_url

None

**Signature:**
```python
def get_webhook_url (self, namespace, name)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 

**Returns:**
None

**Example:**
```python

```

---
### create_webhook

None

**Signature:**
```python
def create_webhook (self, namespace, name, url, events, secret, active = True)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 
- `url` (None): 
- `events` (None): 
- `secret` (None): 
- `active` (None): 

**Returns:**
None

**Example:**
```python

```

---

## Classes

### BitbucketProvider

Bitbucket API provider implementation.

**Inheritance:**
```python

```

**Methods:**
#### authenticate

None

**Signature:**
```python
def authenticate (self)
```

**Parameters:**
- `self` (None): 

**Returns:**
None

---
#### get_repository

None

**Signature:**
```python
def get_repository (self, namespace, name)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 

**Returns:**
None

---
#### list_repositories

None

**Signature:**
```python
def list_repositories (self, namespace, visibility, search, page = 1, per_page = 20)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `visibility` (None): 
- `search` (None): 
- `page` (None): 
- `per_page` (None): 

**Returns:**
None

---
#### get_user

None

**Signature:**
```python
def get_user (self, username)
```

**Parameters:**
- `self` (None): 
- `username` (None): 

**Returns:**
None

---
#### list_merge_requests

None

**Signature:**
```python
def list_merge_requests (self, namespace, name, state, author, labels, page = 1, per_page = 20)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 
- `state` (None): 
- `author` (None): 
- `labels` (None): 
- `page` (None): 
- `per_page` (None): 

**Returns:**
None

---
#### list_issues

None

**Signature:**
```python
def list_issues (self, namespace, name, state, author, assignee, labels, milestone, page = 1, per_page = 20)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 
- `state` (None): 
- `author` (None): 
- `assignee` (None): 
- `labels` (None): 
- `milestone` (None): 
- `page` (None): 
- `per_page` (None): 

**Returns:**
None

---
#### create_merge_request

None

**Signature:**
```python
def create_merge_request (self, namespace, name, title, description, source_branch, target_branch, assignees, reviewers, labels)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 
- `title` (None): 
- `description` (None): 
- `source_branch` (None): 
- `target_branch` (None): 
- `assignees` (None): 
- `reviewers` (None): 
- `labels` (None): 

**Returns:**
None

---
#### create_issue

None

**Signature:**
```python
def create_issue (self, namespace, name, title, description, assignees, labels, milestone)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 
- `title` (None): 
- `description` (None): 
- `assignees` (None): 
- `labels` (None): 
- `milestone` (None): 

**Returns:**
None

---
#### get_file_content

None

**Signature:**
```python
def get_file_content (self, namespace, name, file_path, ref)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 
- `file_path` (None): 
- `ref` (None): 

**Returns:**
None

---
#### create_or_update_file

None

**Signature:**
```python
def create_or_update_file (self, namespace, name, file_path, content, message, branch, author_name, author_email)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 
- `file_path` (None): 
- `content` (None): 
- `message` (None): 
- `branch` (None): 
- `author_name` (None): 
- `author_email` (None): 

**Returns:**
None

---
#### delete_file

None

**Signature:**
```python
def delete_file (self, namespace, name, file_path, message, branch, author_name, author_email)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 
- `file_path` (None): 
- `message` (None): 
- `branch` (None): 
- `author_name` (None): 
- `author_email` (None): 

**Returns:**
None

---
#### get_webhook_url

None

**Signature:**
```python
def get_webhook_url (self, namespace, name)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 

**Returns:**
None

---
#### create_webhook

None

**Signature:**
```python
def create_webhook (self, namespace, name, url, events, secret, active = True)
```

**Parameters:**
- `self` (None): 
- `namespace` (None): 
- `name` (None): 
- `url` (None): 
- `events` (None): 
- `secret` (None): 
- `active` (None): 

**Returns:**
None

---

**Attributes:**

---

## Constants


## Imports

```python
[{'type': 'from_import', 'module': 'base', 'name': 'BaseGitProvider', 'alias': None, 'line': 8, 'level': 1}]
```

## Dependencies

