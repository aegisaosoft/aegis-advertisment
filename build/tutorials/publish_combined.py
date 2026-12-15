# -*- coding: utf-8 -*-
"""Upload the stitched "Get Started" films (mp4/combined/*.mp4, made by mp4/combined/concat.sh from whole episodes)
to YouTube, public, with their captions, and put each at the top of the "Get Started" playlist of its language.

  python publish_combined.py            # upload what is not up yet (state in mp4/combined/published.json)
  python publish_combined.py --dry-run  # print titles, descriptions and chapters only

The films are not episodes: they are not in the series playlist and not on /tutorials (the episodes are).
"""
import io
import json
import os
import subprocess
import sys

import publish

HERE = os.path.dirname(os.path.abspath(__file__))
MP4 = os.path.join(HERE, 'mp4')
OUT = os.path.join(MP4, 'combined')
STATE = os.path.join(OUT, 'published.json')

FILMS = {
    'owner': {
        'episodes': [34, 13, 3, 5, 6],
        'title': {'en': 'MyEZToll — Get started as a fleet owner: the full walkthrough',
                  'es': 'MyEZToll — Primeros pasos como propietario de flota: recorrido completo'},
        'lead': {
            'en': 'Everything a new fleet owner does on day one, in one video: sign up, sign the agreement, connect '
                  'the bank account through Stripe, connect your toll agencies, add your cars and set up the '
                  'transponders.',
            'es': 'Todo lo que un nuevo propietario de flota hace el primer día, en un solo video: registrarse, '
                  'firmar el contrato, conectar la cuenta bancaria a través de Stripe, conectar sus agencias de '
                  'peaje, añadir sus autos y configurar los transpondedores.'},
    },
    'turo': {
        'episodes': [34, 13, 22, 23, 62],
        'title': {'en': 'MyEZToll — Get started with Turo: sign up, Turo CSV, Gmail forwarding, toll invoices',
                  'es': 'MyEZToll — Primeros pasos con Turo: registro, CSV de Turo, reenvío de Gmail, facturas'},
        'lead': {
            'en': 'For Turo hosts, in one video: sign up and connect the bank account, give the portal its own '
                  'mailbox for your Turo mail and forward it from Gmail, link your Turo listings to your cars from '
                  'the Earnings CSV, and send Turo the toll invoice as a JPEG or PDF to get the tolls back.',
            'es': 'Para anfitriones de Turo, en un solo video: registrarse y conectar la cuenta bancaria, dar al '
                  'portal su propio buzón para el correo de Turo y reenviarlo desde Gmail, vincular sus anuncios de '
                  'Turo con sus autos desde el CSV de ganancias, y enviar a Turo la factura de peajes en JPEG o PDF '
                  'para recuperar los peajes.'},
    },
}
TAIL = {
    'en': 'Each part is also its own episode in the MyEZToll Owner Portal series.\nPortal: owner.myeztoll.com\n'
          'Subtitles are available on this video — turn them on with the CC button.',
    'es': 'Cada parte es también un episodio de la serie del Portal del Propietario MyEZToll.\n'
          'Portal: owner.myeztoll.com\nEste video tiene subtítulos: actívelos con el botón CC.',
}


def ep_file(num, lang):
    hits = [f for f in os.listdir(MP4) if f.startswith('myeztoll-tutorial-%02d-' % num) and f.endswith('-%s.mp4' % lang)]
    if len(hits) != 1:
        raise SystemExit('episode %d %s: %r' % (num, lang, hits))
    return os.path.join(MP4, hits[0])


def duration(path):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                          '-of', 'csv=p=0', path]).decode().strip())


def stamp(sec):
    sec = int(sec)
    return '%d:%02d' % (sec // 60, sec % 60)


def description(film, lang):
    import episodes
    t, lines = 0.0, []
    for num in film['episodes']:
        lines.append('%s %s' % (stamp(t), episodes.BY_NUM[num].title[lang]))
        t += duration(ep_file(num, lang))
    return '%s\n\n%s\n\n%s' % (film['lead'][lang], '\n'.join(lines), TAIL[lang])


def main(argv):
    dry = '--dry-run' in argv
    state = json.loads(io.open(STATE, encoding='utf-8').read()) if os.path.exists(STATE) else {}
    groups = publish.group_ids()['get-started']
    yt = None if dry else publish.service()
    for name, film in FILMS.items():
        for lang in ('en', 'es'):
            key = 'myeztoll-get-started-%s-%s' % (name, lang)
            path = os.path.join(OUT, key + '.mp4')
            title = film['title'][lang]
            assert len(title) <= 100, title
            desc = description(film, lang)
            if dry:
                print('=== %s (%d chars)\n%s\n\n%s\n' % (key, len(title), title, desc))
                continue
            st = state.get(key, {})
            if st.get('videoId') and st.get('captions') and st.get('playlist'):
                print('%s: done (%s)' % (key, st['videoId']))
                continue
            if st.get('videoId'):
                vid = st['videoId']
                print('%s: up (%s), finishing' % (key, vid))
            else:
                entry = {'file': path, 'lang': lang, 'title': title, 'description': desc, 'audience': 'owner'}
                print('%s: uploading' % key)
                vid = publish.upload_video(yt, entry, key)
                state[key] = st = {'videoId': vid}
                io.open(STATE, 'w', encoding='utf-8').write(json.dumps(state, indent=1))
            srt = os.path.join(OUT, key + '.srt')
            if os.path.exists(srt) and not st.get('captions'):
                from googleapiclient.http import MediaFileUpload
                body = {'snippet': {'videoId': vid, 'language': publish.LANG[lang], 'name': '', 'isDraft': False}}
                try:
                    publish.call(yt.captions().insert(part='snippet', body=body,
                                                      media_body=MediaFileUpload(srt, mimetype='application/octet-stream')))
                    st['captions'] = True
                    io.open(STATE, 'w', encoding='utf-8').write(json.dumps(state, indent=1))
                except Exception as e:     # noqa: BLE001 - the video is up; captions can be added later
                    print('  captions not attached yet: %s' % str(e)[:200])
            if st.get('playlist'):
                continue
            publish.call(yt.playlistItems().insert(part='snippet', body={'snippet': {
                'playlistId': groups[lang], 'position': 0,
                'resourceId': {'kind': 'youtube#video', 'videoId': vid}}}))
            st['playlist'] = groups[lang]
            io.open(STATE, 'w', encoding='utf-8').write(json.dumps(state, indent=1))
            print('  https://youtu.be/%s' % vid)


if __name__ == '__main__':
    main(sys.argv[1:])
