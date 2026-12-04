from django.db import migrations, models
import django.db.models.deletion

from apps.oi.characters_text import item_names


BATCH = 5000


def store_text_characters(apps, schema_editor):
    """Store the names of the characters text of every sequence."""
    story = apps.get_model('gcd', 'Story')
    stored = apps.get_model('gcd', 'StoryTextCharacters')
    database = schema_editor.connection.alias
    stories = story.objects.using(database).filter(deleted=False) \
                           .exclude(characters='').order_by('id')
    last = 0
    while True:
        batch = list(stories.filter(id__gt=last)
                            .values_list('id', 'characters')[:BATCH])
        if not batch:
            break
        stored.objects.using(database).bulk_create(
          stored(story_id=story_id, names=item_names(text))
          for story_id, text in batch)
        last = batch[-1][0]


class Migration(migrations.Migration):
    """
    The names of the characters text of each sequence, which the list of
    the names of a series reads instead of all the texts of the series.
    """

    dependencies = [
        ('gcd', '0076_story_issue_longest_index'),
    ]

    operations = [
        migrations.CreateModel(
            name='StoryTextCharacters',
            fields=[
                ('story', models.OneToOneField(
                  on_delete=django.db.models.deletion.CASCADE,
                  primary_key=True, related_name='text_characters',
                  serialize=False, to='gcd.story')),
                ('names', models.JSONField()),
            ],
            options={
                'db_table': 'gcd_story_text_characters',
            },
        ),
        migrations.RunPython(store_text_characters,
                             migrations.RunPython.noop),
    ]
