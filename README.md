# DjangoGramm

A web service for posting, sharing, and viewing pictures. Users can manage profiles, follow others, and interact with content through a dynamic image feed.

## Features

* **User Profiles:** Automatic redirect to profile after registration to add full name, bio, and avatar.
* **Social Auth:** Login via GitHub and Google.
* **Social Interaction:** Subscribe/unsubscribe and like/unlike functionality implemented with AJAX.
* **Media Management:** Image uploads and storage integrated with Cloudinary.
* **Image Feed:** A main page showing posts from followed users in reverse chronological order.
* **Testing:** High code reliability with a suite of unit tests.

## Tech Stack

* **Framework:** Django
* **Database:** PostgreSQL
* **Image Hosting:** Cloudinary
* **Infrastructure:** Docker, Docker Compose
* **Frontend:** HTML/CSS, AJAX (JavaScript)

## How to Run

```bash
docker compose up --build -d    
```# djangogramm
