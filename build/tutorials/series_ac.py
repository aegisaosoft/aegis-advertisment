# -*- coding: utf-8 -*-
"""Episode 72, new on 30.12.2026: the visual designer of the owner's site on My E-Z Wheels.

Frames (`sd-4*` the designer in the tabs of the design page, `st-13` and `st-14` the site: capture-storefront.js) are the
real owner-web and myezwheels builds with every answer made up. Facts checked against VisualDesigner.tsx and
visualDesign.ts of owner-web, and DesignEditLayer.tsx and DesignText.tsx of myezwheels, on prod since 30.12.2026.
"""
from model import B, E
from series_aa import WIDE
from series_ab import SITE, at, view

EP72 = E(
    72, 'myezwheels-visual-designer',
    'Visual designer: change your website right on the page',
    'Diseñador visual: cambie su sitio directamente en la página',
    'Click, type, upload a picture, and save',
    'Haga clic, escriba, suba una imagen y guarde',
    [
        B(en='You can change your website right on the page: click what you want to change, type, and see the result at once.',
          es='Puede cambiar su sitio directamente en la página: haga clic en lo que quiera cambiar, escriba y vea el resultado al momento.',
          label_en='Change the site on the page itself', label_es='Cambie el sitio en la propia página', shot='sd-42-title', url='/design', cam=view(0.6, 0.6, 1.3)),
        B(en='In the portal, open Company, then Storefront Design.',
          es='En el portal, abra Empresa y después Diseño del escaparate.',
          label_en='Company · Storefront Design', label_es='Empresa · Diseño del escaparate', **at('sd-40-open', 'menu', zoom=1.7, click=1.8)),
        B(en='Open the Home tab.',
          es='Abra la pestaña Inicio.',
          label_en='The Home tab', label_es='La pestaña Inicio',
          **at('sd-40-open', 'home', zoom=1.8, click=0.9)),
        B(en='Your own site opens right here. On the right is a panel. It shows the settings of whatever you click.',
          es='Su propio sitio se abre aquí mismo. A la derecha hay un panel. Muestra los ajustes de lo que usted pulse.',
          label_en='Your site and the panel', label_es='Su sitio y el panel',
          **at('sd-41-designer', 'panel', zoom=1.0)),
        B(en='Start with the big heading. Click it, and type your own words right there.',
          es='Empiece por el título grande. Haga clic en él y escriba su propio texto ahí mismo.',
          label_en='Type on the page', label_es='Escriba en la página', **at('sd-42-title', 'title', zoom=2.1, click=1.4)),
        B(en='Under it are short notes. Click one. In the panel you see its icon, its title and its text.',
          es='Debajo hay notas breves. Haga clic en una. En el panel verá su icono, su título y su texto.',
          label_en='A note', label_es='Una nota', **at('sd-43-note', 'note', zoom=2.4, click=1.8)),
        B(en='Do you want a picture instead of the icon? Press Upload and choose the file. The picture is on the page at once.',
          es='¿Quiere una imagen en lugar del icono? Pulse Subir y elija el archivo. La imagen aparece en la página al momento.',
          label_en='Upload a picture', label_es='Subir una imagen', **at('sd-44-picture', 'picture', zoom=1.5)),
        B(en='The big photo is changed in the same way. Click the top of the page, and in the panel you find the banner and the background image.',
          es='La foto grande se cambia igual. Haga clic en la parte superior de la página y en el panel encontrará el banner y la imagen de fondo.',
          label_en='Banner and background', label_es='Banner y fondo', **at('sd-45-top', 'banner', 'background', zoom=1.5)),
        B(en='Now a new section. Press Add Section, and an empty one appears on the page.',
          es='Ahora, una sección nueva. Pulse Agregar sección y aparecerá una vacía en la página.',
          label_en='Add Section', label_es='Agregar sección', **at('sd-46-empty', 'section', zoom=1.5)),
        B(en='Give it a heading, a description and notes. In the panel you choose its colors and how the notes are placed.',
          es='Póngale un título, una descripción y notas. En el panel elige sus colores y cómo se colocan las notas.',
          label_en='Fill in the section', label_es='Rellene la sección', shot='sd-47-section', cam=view(0.62, 0.62, 1.3)),
        B(en='With the buttons in its corner you move the section up or down, add a note, or delete it.',
          es='Con los botones de la esquina sube o baja la sección, añade una nota o la elimina.',
          label_en='Move, add, delete', label_es='Mover, añadir, eliminar', **at('sd-47-section', 'tools', zoom=2.5)),
        B(en='Did something go wrong? The two arrows at the top undo your last change, and bring it back.',
          es='¿Algo salió mal? Las dos flechas de arriba deshacen el último cambio y lo recuperan.',
          label_en='Undo and Redo', label_es='Deshacer y Rehacer', **at('sd-42-title', 'undo', zoom=2.0)),
        B(en='The About and Contact pages are changed in the same way. Each has its own tab.',
          es='Las páginas Acerca de y Contacto se cambian igual. Cada una tiene su propia pestaña.',
          label_en='Other pages', label_es='Otras páginas',
          **at('sd-48-about', 'others', zoom=1.5)),
        B(en='Press Phone to see how it looks on a phone. And the arrows in the corner open the designer on the full screen.',
          es='Pulse Teléfono para ver cómo queda en un teléfono. Y las flechas de la esquina abren el diseñador a pantalla completa.',
          label_en='On a phone, on the full screen', label_es='En un teléfono, a pantalla completa',
          **at('sd-49-phone', 'devices', 'full', zoom=1.35)),
        B(en='Until now, visitors see the old site. Press Save, and they see the new one. Then the texts are translated into the languages of your site.',
          es='Hasta ahora, los visitantes ven el sitio anterior. Pulse Guardar y verán el nuevo. Después, los textos se traducen a los idiomas de su sitio.',
          label_en='Save', label_es='Guardar', **at('sd-4a-save', 'save', zoom=1.8, click=3.4)),
        B(en='And here is your site, with the new heading and the new picture.',
          es='Y este es su sitio, con el título nuevo y la imagen nueva.',
          label_en='The result', label_es='El resultado', shot='st-13-designed', url=SITE, cam=WIDE),
        B(en='And further down, the new section.',
          es='Y más abajo, la sección nueva.',
          label_en='The new section', label_es='La sección nueva', shot='st-14-section', cam=WIDE, hold=1.2),
    ])

EPISODES = [EP72]
