"""The names of the characters text stored at the approval of a sequence."""
import pytest
from django.core.cache import cache
from django.urls import reverse

from apps.oi.characters_text import _Reader


def _not_read(reader):
    """Stands for the reader: the page must not read a text."""
    raise AssertionError('the page read the text %r' % reader.text)


def _rows(client, series):
    """(name, issues, sequences) of each row of the list of the series."""
    cache.clear()
    url = reverse('series_text_characters', kwargs={'series_id': series.id})
    response = client.get(url)
    assert response.status_code == 200
    return [(row.record['name'], row.record['issue_count'],
             row.record['sequence_count'])
            for row in response.context['table'].paginated_rows], \
        response.context['result_disclaimer']


@pytest.mark.django_db
def test_list_reads_the_names_stored_at_approval(client, any_added_story,
                                                 monkeypatch):
    """The approval stores the names; the list reads no text."""
    monkeypatch.setattr(_Reader, 'run', _not_read)

    rows, disclaimer = _rows(client, any_added_story.issue.series)

    assert rows == [('Blah Blah', 1, 1)]


@pytest.mark.django_db
def test_edit_stores_the_new_names(client, any_edit_story_rev, monkeypatch):
    """An approved edit of the text replaces the stored names."""
    any_edit_story_rev.characters = 'New Hero; Broken (cameo'
    any_edit_story_rev.save()
    any_edit_story_rev.commit_to_display()
    monkeypatch.setattr(_Reader, 'run', _not_read)

    rows, disclaimer = _rows(client, any_edit_story_rev.story.issue.series)

    assert rows == [('New Hero', 1, 1)]
    assert '1 item in 1 sequence could not be read' in disclaimer


@pytest.mark.django_db
def test_an_emptied_text_has_no_stored_names(any_edit_story_rev):
    """An approved edit that empties the text drops the stored names."""
    # Imported here so that the tests above also run without the model.
    from apps.gcd.models import StoryTextCharacters
    story = any_edit_story_rev.story
    assert StoryTextCharacters.objects.get(story=story).names == \
        ['Blah Blah']
    any_edit_story_rev.characters = ''
    any_edit_story_rev.save()

    any_edit_story_rev.commit_to_display()

    assert not StoryTextCharacters.objects.filter(story=story).exists()
