#!/bin/sh

# create SQLite FTS5 virtual table for faster text search
# https://forum.xojo.com/t/sqlite-fts5-how-to-stay-in-sync-virtual-table-with-the-database/55938/5
sqlite3 podcastindex_feeds.db 'CREATE VIRTUAL TABLE podcastsFTS USING FTS5(id UNINDEXED, title, description, itunesAuthor); INSERT INTO podcastsFTS(id, title, description, itunesAuthor) SELECT id, title, description, itunesAuthor FROM podcasts;'
