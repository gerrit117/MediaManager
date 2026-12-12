from pathlib import Path
from types import SimpleNamespace as NS
from media_manager.library import catalogue_suffix, catalogued_roots
from media_manager.library_availability import season_presence, catalogued_show_files


def setup_library(tmp_path):
    root=tmp_path/'tv';actual=root/'Tulsa King';actual.mkdir(parents=True)
    s1,s4,s5=[NS(id=n,number=n) for n in (1,4,5)]
    show=NS(seasons=[s1,s4,s5])
    rows={1:[],4:[],5:[]}
    service=NS(tv_repository=NS(get_season_files_by_season_id=lambda sid:rows[sid]),
        get_root_show_directory=lambda show:root/'Tulsa King (2022) [tvdbid-413215]',
        get_root_season_directory=lambda show,n:root/'Tulsa King (2022) [tvdbid-413215]'/f'Season {n}')
    def episode(season,number):
        p=actual/f'Season {season}'/f'Tulsa King - S{season:02d}E{number:02d}.mkv'
        p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b'fixture');return p
    return root,actual,show,rows,service,episode


def test_new_and_replaced_episodes_appear_without_rescanning_catalogue(tmp_path):
    root,actual,show,rows,service,episode=setup_library(tmp_path)
    old=episode(4,4);rows[4]=[NS(file_path_suffix=catalogue_suffix(actual),source_files=[str(old)])]
    assert season_presence(service,show,show.seasons[1])=={4}
    for n in range(1,10):episode(4,n)
    assert season_presence(service,show,show.seasons[1])==set(range(1,10))
    old.unlink()
    assert season_presence(service,show,show.seasons[1])==set(range(1,10))-{4}
    assert rows[4][0].source_files==[str(old)],'read-only discovery must not mutate catalogue rows'


def test_new_season_found_via_another_seasons_stale_source(tmp_path):
    root,actual,show,rows,service,episode=setup_library(tmp_path)
    old=episode(1,1);rows[1]=[NS(file_path_suffix=catalogue_suffix(actual),source_files=[str(old)])];old.unlink()
    episode(5,1)
    assert season_presence(service,show,show.seasons[2])=={1}


def test_nearby_series_and_unverified_sources_never_expand_scan(tmp_path):
    root,actual,show,rows,service,episode=setup_library(tmp_path)
    episode(4,1)
    other=root/'Other Show';other.mkdir();stray=other/'Other.S04E02.mkv';stray.write_bytes(b'fixture')
    rows[4]=[NS(file_path_suffix='MANUAL-record',source_files=[])]
    assert season_presence(service,show,show.seasons[1])==set()
    rows[4]=[NS(file_path_suffix=catalogue_suffix(actual),source_files=[str(actual/'gone.S04E01.mkv')])]
    assert season_presence(service,show,show.seasons[1])=={1}


def test_catalogue_root_boundary_and_hash_are_enforced(tmp_path):
    root,actual,show,rows,service,episode=setup_library(tmp_path)
    outside=tmp_path/'outside';outside.mkdir();file=outside/'S04E09.mkv';file.write_bytes(b'fixture')
    bad=[NS(file_path_suffix=catalogue_suffix(outside),source_files=[str(file)]),NS(file_path_suffix=catalogue_suffix(root),source_files=[str(actual/'S04E01.mkv')]),NS(file_path_suffix='CATALOGUED-wrong',source_files=[str(actual/'S04E01.mkv')])]
    assert catalogued_roots(root,bad)==set()
    link=actual/'escape';link.symlink_to(outside,target_is_directory=True)
    assert catalogued_roots(root,[NS(file_path_suffix=catalogue_suffix(outside),source_files=[str(link/'S04E09.mkv')])])==set()


def test_shared_catalogue_snapshot_covers_all_seasons(tmp_path):
    root,actual,show,rows,service,episode=setup_library(tmp_path)
    first=episode(1,1);episode(4,2);rows[1]=[NS(file_path_suffix=catalogue_suffix(actual),source_files=[str(first)])]
    files=catalogued_show_files(service,show)
    assert season_presence(service,show,show.seasons[0],catalogued_files=files)=={1}
    assert season_presence(service,show,show.seasons[1],catalogued_files=files)=={2}
