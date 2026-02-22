from sentence_transformers import SentenceTransformer
import numpy as np
from db import get_connection

model = SentenceTransformer("all-MiniLM-L6-v2")

title = "Tipsy’s Top-Secret School for Dogs"
content = """
The yellow bus pulled up to the curb with a happy honk-honk! On the side, it didn't have numbers. Instead, it had a big, bright picture of a golden bone.

Tipsy, a shiny black Labrador with a tail that went thump-thump-thump against the floor, hopped onto the bus. She was wearing her favorite blue backpack. Inside was a soft tennis ball and a baggy of crunchy liver treats.

"Good morning, Tipsy!" barked the bus driver, a big Bulldog named Barney. Tipsy found a seat next to a fluffy Poodle and wagged her tail hello.

The Secret School
When the bus reached the school, the dogs walked inside on their four paws, looking like very "Good Dogs." But as soon as the doors clicked shut and the humans went away, something magical happened.

Pop! Pop! Pop!

All the dogs stood up on their back legs! They walked just like people. Tipsy stood up tall, dusted off her black fur, and walked to her classroom.

In Dog School, they didn't just learn to sit and stay. They learned how to take care of their humans.

Fun Classes for Furry Friends
Tipsy’s first class was The Art of the Big Hug.
"Class," said the teacher, a tall Great Dane wearing a polka-dot tie. "When your human is sad, what do you do?"

Tipsy raised her paw. "You trot over, put your chin on their lap, and look up with big, sparkly eyes!"

"Perfect, Tipsy!" said the teacher.

Next was The Snack Hunt. Tipsy and her friends practiced walking quietly on their tippy-paws to find hidden treats. Tipsy was the best at this because her nose was like a superpower. She could smell a tiny piece of cheese from a mile away!

At lunchtime, the dogs didn't eat from bowls on the floor. They sat at little tables and used napkins. Tipsy shared her liver treats with a small Beagle who had forgotten his lunch.

The Most Important Lesson
Before the school day ended, all the dogs gathered in the gym. The teacher stood in the middle.

"Remember," the teacher said. "Our humans have a hard time. They lose their keys, they get tired, and they forget to play sometimes. Our job is to be their best friends."

Tipsy nodded. She knew that being a dog was the most important job in the world.

Heading Home
When the yellow bus dropped Tipsy back at her house, she dropped back down onto her four paws. She wiggled her nose and waited.

When her owner opened the door, Tipsy didn't act like a student who could walk on two legs. She acted like a silly, happy puppy! She did a big "Zoomie" around the living room and gave her owner a giant, slobbery kiss.

Tipsy’s owner laughed and hugged her. "Oh, Tipsy! You’re such a good girl. Did you just sleep all day?"

Tipsy just winked. It was her little secret.
"""

source = "manual_test"
word_count = len(content.split())

embedding = model.encode(content)
embedding = embedding.astype(np.float32).tolist()

with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute(
            """
            INSERT INTO stories (title, content, source, word_count, embedding)
            VALUES (%s, %s, %s, %s, %s)
            RETURNING id;
            """,
            (title, content, source, word_count, embedding),
        )
        story_id = cur.fetchone()[0]
        print(f"Inserted story with ID: {story_id}")

print("Done.")
