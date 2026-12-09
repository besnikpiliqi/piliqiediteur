'use strict';
/* ==================================================================
   ÉCRANS RÉELS DE PILIQI (dépôt, lecture seule) : boîte à outils façon
   Filament 3, coque des trois panneaux (société, établissement, cabinet).
   Les écrans repris du dépôt gardent leurs libellés, champs, aides,
   colonnes, actions et notifications ; les ajouts du cahier des charges
   restent dans un groupe « proposé ».
   ================================================================== */

/* ------------------------------------------------------------------ icônes Heroicons (contour, 24 px) */
Object.assign(ICONS, {
  'h-home': '<path d="m2.25 12 8.954-8.955c.44-.439 1.152-.439 1.591 0L21.75 12M4.5 9.75v10.125c0 .621.504 1.125 1.125 1.125H9.75v-4.875c0-.621.504-1.125 1.125-1.125h2.25c.621 0 1.125.504 1.125 1.125V21h4.125c.621 0 1.125-.504 1.125-1.125V9.75M8.25 21h8.25"/>',
  'h-briefcase': '<path d="M20.25 14.15v4.25c0 1.094-.787 2.036-1.872 2.18-2.087.277-4.216.42-6.378.42s-4.291-.143-6.378-.42c-1.085-.144-1.872-1.086-1.872-2.18v-4.25m16.5 0a2.18 2.18 0 0 0 .75-1.661V8.706c0-1.081-.768-2.015-1.837-2.175a48.114 48.114 0 0 0-3.413-.387m4.5 8.006c-.194.165-.42.295-.673.38A23.978 23.978 0 0 1 12 15.75c-2.648 0-5.195-.429-7.577-1.22a2.016 2.016 0 0 1-.673-.38m0 0A2.18 2.18 0 0 1 3 12.489V8.706c0-1.081.768-2.015 1.837-2.175a48.111 48.111 0 0 1 3.413-.387m7.5 0V5.25A2.25 2.25 0 0 0 13.5 3h-3a2.25 2.25 0 0 0-2.25 2.25v.894m7.5 0a48.667 48.667 0 0 0-7.5 0"/>',
  'h-users': '<path d="M15 19.128a9.38 9.38 0 0 0 2.625.372 9.337 9.337 0 0 0 4.121-.952 4.125 4.125 0 0 0-7.533-2.493M15 19.128v-.003c0-1.113-.285-2.16-.786-3.07M15 19.128v.106A12.318 12.318 0 0 1 8.624 21c-2.331 0-4.512-.645-6.374-1.766l-.001-.109a6.375 6.375 0 0 1 11.964-3.07M12 6.375a3.375 3.375 0 1 1-6.75 0 3.375 3.375 0 0 1 6.75 0Zm8.25 2.25a2.625 2.625 0 1 1-5.25 0 2.625 2.625 0 0 1 5.25 0Z"/>',
  'h-shield': '<path d="M9 12.75 11.25 15 15 9.75m-3-7.036A11.959 11.959 0 0 1 3.598 6 11.99 11.99 0 0 0 3 9.749c0 5.592 3.824 10.29 9 11.623 5.176-1.332 9-6.03 9-11.622 0-1.31-.21-2.571-.598-3.751h-.152c-3.196 0-6.1-1.248-8.25-3.285Z"/>',
  'h-id': '<path d="M15 9h3.75M15 12h3.75M15 15h3.75M4.5 19.5h15a2.25 2.25 0 0 0 2.25-2.25V6.75A2.25 2.25 0 0 0 19.5 4.5h-15a2.25 2.25 0 0 0-2.25 2.25v10.5A2.25 2.25 0 0 0 4.5 19.5Zm6-10.125a1.875 1.875 0 1 1-3.75 0 1.875 1.875 0 0 1 3.75 0Zm1.294 6.336a6.721 6.721 0 0 1-3.17.789 6.721 6.721 0 0 1-3.168-.789 3.376 3.376 0 0 1 6.338 0Z"/>',
  'h-store': '<path d="M13.5 21v-7.5a.75.75 0 0 1 .75-.75h3a.75.75 0 0 1 .75.75V21m-4.5 0H2.36m11.14 0H18m0 0h3.64m-1.39 0V9.349M3.75 21V9.349m0 0a3.001 3.001 0 0 0 3.75-.615A2.993 2.993 0 0 0 9.75 9.75c.896 0 1.7-.393 2.25-1.016a2.993 2.993 0 0 0 2.25 1.016c.896 0 1.7-.393 2.25-1.015a3.001 3.001 0 0 0 3.75.614m-16.5 0a3.004 3.004 0 0 1-.621-4.72l1.189-1.19A1.5 1.5 0 0 1 5.378 3h13.243a1.5 1.5 0 0 1 1.06.44l1.19 1.189a3 3 0 0 1-.621 4.72M6.75 18h3.75a.75.75 0 0 0 .75-.75V13.5a.75.75 0 0 0-.75-.75H6.75a.75.75 0 0 0-.75.75v3.75c0 .414.336.75.75.75Z"/>',
  'h-scale': '<path d="M12 3v17.25m0 0c-1.472 0-2.882.265-4.185.75M12 20.25c1.472 0 2.882.265 4.185.75M18.75 4.97A48.416 48.416 0 0 0 12 4.5c-2.291 0-4.545.16-6.75.47m13.5 0c1.01.143 2.01.317 3 .52m-3-.52 2.62 10.726c.122.499-.106 1.028-.589 1.202a5.988 5.988 0 0 1-2.031.352 5.988 5.988 0 0 1-2.031-.352c-.483-.174-.711-.703-.59-1.202L18.75 4.971Zm-16.5.52c.99-.203 1.99-.377 3-.52m0 0 2.62 10.726c.122.499-.106 1.028-.589 1.202a5.989 5.989 0 0 1-2.031.352 5.989 5.989 0 0 1-2.031-.352c-.483-.174-.711-.703-.59-1.202L5.25 4.971Z"/>',
  'h-banknotes': '<path d="M2.25 18.75a60.07 60.07 0 0 1 15.797 2.101c.727.198 1.453-.342 1.453-1.096V18.75M3.75 4.5v.75A.75.75 0 0 1 3 6h-.75m0 0v-.375c0-.621.504-1.125 1.125-1.125H20.25M2.25 6v9m18-10.5v.75c0 .414.336.75.75.75h.75m-1.5-1.5h.375c.621 0 1.125.504 1.125 1.125v9.75c0 .621-.504 1.125-1.125 1.125h-.375m1.5-1.5H21a.75.75 0 0 0-.75.75v.75m0 0H3.75m0 0h-.375a1.125 1.125 0 0 1-1.125-1.125V15m1.5 1.5v-.75A.75.75 0 0 0 3 15h-.75M15 10.5a3 3 0 1 1-6 0 3 3 0 0 1 6 0Zm3 0h.008v.008H18V10.5Zm-12 0h.008v.008H6V10.5Z"/>',
  'h-receipt': '<path d="m9 14.25 6-6m4.5-3.493V21.75l-3.75-1.5-3.75 1.5-3.75-1.5-3.75 1.5V4.757c0-1.108.806-2.057 1.907-2.185a48.507 48.507 0 0 1 11.186 0c1.1.128 1.907 1.077 1.907 2.185ZM9.75 9h.008v.008H9.75V9Zm.375 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm4.125 4.5h.008v.008h-.008V13.5Zm.375 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Z"/>',
  'h-download': '<path d="M3 16.5v2.25A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75V16.5M16.5 12 12 16.5m0 0L7.5 12m4.5 4.5V3"/>',
  'h-clipboard': '<path d="M9 12h3.75M9 15h3.75M9 18h3.75m3 .75H18a2.25 2.25 0 0 0 2.25-2.25V6.108c0-1.135-.845-2.098-1.976-2.192a48.424 48.424 0 0 0-1.123-.08m-5.801 0c-.065.21-.1.433-.1.664 0 .414.336.75.75.75h4.5a.75.75 0 0 0 .75-.75 2.25 2.25 0 0 0-.1-.664m-5.8 0A2.251 2.251 0 0 1 13.5 2.25H15c1.012 0 1.867.668 2.15 1.586m-5.8 0c-.376.023-.75.05-1.124.08C9.095 4.01 8.25 4.973 8.25 6.108V8.25m0 0H4.875c-.621 0-1.125.504-1.125 1.125v11.25c0 .621.504 1.125 1.125 1.125h9.75c.621 0 1.125-.504 1.125-1.125V9.375c0-.621-.504-1.125-1.125-1.125H8.25ZM6.75 12h.008v.008H6.75V12Zm0 3h.008v.008H6.75V15Zm0 3h.008v.008H6.75V18Z"/>',
  'h-plus': '<path d="M12 4.5v15m7.5-7.5h-15"/>',
  'h-pencil': '<path d="m16.862 4.487 1.687-1.688a1.875 1.875 0 1 1 2.652 2.652L10.582 16.07a4.5 4.5 0 0 1-1.897 1.13L6 18l.8-2.685a4.5 4.5 0 0 1 1.13-1.897l8.932-8.931Zm0 0L19.5 7.125M18 14v4.75A2.25 2.25 0 0 1 15.75 21H5.25A2.25 2.25 0 0 1 3 18.75V8.25A2.25 2.25 0 0 1 5.25 6H10"/>',
  'h-check': '<path d="M9 12.75 11.25 15 15 9.75M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z"/>',
  'h-uturn': '<path d="M9 15 3 9m0 0 6-6M3 9h12a6 6 0 0 1 0 12h-3"/>',
  'h-wrench': '<path d="M21.75 6.75a4.5 4.5 0 0 1-4.884 4.484c-1.076-.091-2.264.071-2.95.904l-7.152 8.684a2.548 2.548 0 1 1-3.586-3.586l8.684-7.152c.833-.686.995-1.874.904-2.95a4.5 4.5 0 0 1 6.336-4.486l-3.276 3.276a3.004 3.004 0 0 0 2.25 2.25l3.276-3.276c.256.565.398 1.192.398 1.852Z"/>',
  'h-eye': '<path d="M2.036 12.322a1.012 1.012 0 0 1 0-.639C3.423 7.51 7.36 4.5 12 4.5c4.638 0 8.573 3.007 9.963 7.178.07.207.07.431 0 .639C20.577 16.49 16.64 19.5 12 19.5c-4.638 0-8.573-3.007-9.963-7.178Z"/><path d="M15 12a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z"/>',
  'h-trash': '<path d="m14.74 9-.346 9m-4.788 0L9.26 9m9.968-3.21c.342.052.682.107 1.022.166m-1.022-.165L18.16 19.673a2.25 2.25 0 0 1-2.244 2.077H8.084a2.25 2.25 0 0 1-2.244-2.077L4.772 5.79m14.456 0a48.108 48.108 0 0 0-3.478-.397m-12 .562c.34-.059.68-.114 1.022-.165m0 0a48.11 48.11 0 0 1 3.478-.397m7.5 0v-.916c0-1.18-.91-2.164-2.09-2.201a51.964 51.964 0 0 0-3.32 0c-1.18.037-2.09 1.022-2.09 2.201v.916m7.5 0a48.667 48.667 0 0 0-7.5 0"/>',
  'h-tag': '<path d="M9.568 3H5.25A2.25 2.25 0 0 0 3 5.25v4.318c0 .597.237 1.17.659 1.591l9.581 9.581c.699.699 1.78.872 2.607.33a18.095 18.095 0 0 0 5.223-5.223c.542-.827.369-1.908-.33-2.607L11.16 3.66A2.25 2.25 0 0 0 9.568 3Z"/><path d="M6 6h.008v.008H6V6Z"/>',
  'h-x': '<path d="M6 18 18 6M6 6l12 12"/>',
  'h-ok': '<path d="M9 12.75 11.25 15 15 9.75M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z"/>',
  'h-warn': '<path d="M12 9v3.75m-9.303 3.376c-.866 1.5.217 3.374 1.948 3.374h14.71c1.73 0 2.813-1.874 1.948-3.374L13.949 3.378c-.866-1.5-3.032-1.5-3.898 0L2.697 16.126ZM12 15.75h.007v.008H12v-.008Z"/>',
  'h-info': '<path d="m11.25 11.25.041-.02a.75.75 0 0 1 1.063.852l-.708 2.836a.75.75 0 0 0 1.063.853l.041-.021M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Zm-9-3.75h.008v.008H12V8.25Z"/>',
  'h-chev': '<path d="m8.25 4.5 7.5 7.5-7.5 7.5"/>',
  'h-chevd': '<path d="m19.5 8.25-7.5 7.5-7.5-7.5"/>',
  'h-office': '<path d="M3.75 21h16.5M4.5 3h15M5.25 3v18m13.5-18v18M9 6.75h1.5m-1.5 3h1.5m-1.5 3h1.5m3-6H15m-1.5 3H15m-1.5 3H15M9 21v-3.375c0-.621.504-1.125 1.125-1.125h3.75c.621 0 1.125.504 1.125 1.125V21"/>',
  'h-logout': '<path d="M15.75 9V5.25A2.25 2.25 0 0 0 13.5 3h-6a2.25 2.25 0 0 0-2.25 2.25v13.5A2.25 2.25 0 0 0 7.5 21h6a2.25 2.25 0 0 0 2.25-2.25V15m3 0 3-3m0 0-3-3m3 3H9"/>',
  'h-doc': '<path d="M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m2.25 0H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z"/>',
  'h-cube': '<path d="m21 7.5-9-5.25L3 7.5m18 0-9 5.25m9-5.25v9l-9 5.25M3 7.5l9 5.25M3 7.5v9l9 5.25m0-9v9"/>',
  'h-truck': '<path d="M8.25 18.75a1.5 1.5 0 0 1-3 0m3 0a1.5 1.5 0 0 0-3 0m3 0h6m-9 0H3.375a1.125 1.125 0 0 1-1.125-1.125V14.25m17.25 4.5a1.5 1.5 0 0 1-3 0m3 0a1.5 1.5 0 0 0-3 0m3 0h1.125c.621 0 1.129-.504 1.09-1.124a17.902 17.902 0 0 0-3.213-9.193 2.056 2.056 0 0 0-1.58-.86H14.25M16.5 18.75h-2.25m0-11.177v-.958c0-.568-.422-1.048-.987-1.106a48.554 48.554 0 0 0-10.026 0 1.106 1.106 0 0 0-.987 1.106v7.635m12-6.677v6.677m0 4.5v-4.5m0 0h-12"/>',
  'h-cog': '<path d="M9.594 3.94c.09-.542.56-.94 1.11-.94h2.593c.55 0 1.02.398 1.11.94l.213 1.281c.063.374.313.686.645.87.074.04.147.083.22.127.325.196.72.257 1.075.124l1.217-.456a1.125 1.125 0 0 1 1.37.49l1.296 2.247a1.125 1.125 0 0 1-.26 1.431l-1.003.827c-.293.241-.438.613-.43.992a7.723 7.723 0 0 1 0 .255c-.008.378.137.75.43.991l1.004.827c.424.35.534.955.26 1.43l-1.298 2.247a1.125 1.125 0 0 1-1.369.491l-1.217-.456c-.355-.133-.75-.072-1.076.124a6.47 6.47 0 0 1-.22.128c-.331.183-.581.495-.644.869l-.213 1.281c-.09.543-.56.94-1.11.94h-2.594c-.55 0-1.019-.398-1.11-.94l-.213-1.281c-.062-.374-.312-.686-.644-.87a6.52 6.52 0 0 1-.22-.127c-.325-.196-.72-.257-1.076-.124l-1.217.456a1.125 1.125 0 0 1-1.369-.49l-1.297-2.247a1.125 1.125 0 0 1 .26-1.431l1.004-.827c.292-.24.437-.613.43-.991a6.932 6.932 0 0 1 0-.255c.007-.38-.138-.751-.43-.992l-1.004-.827a1.125 1.125 0 0 1-.26-1.43l1.297-2.247a1.125 1.125 0 0 1 1.37-.491l1.216.456c.356.133.751.072 1.076-.124.072-.044.146-.086.22-.128.332-.183.582-.495.644-.869l.214-1.28Z"/><path d="M15 12a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z"/>',
  'h-card': '<path d="M2.25 8.25h19.5M2.25 9h19.5m-16.5 5.25h6m-6 2.25h3m-3.75 3h15a2.25 2.25 0 0 0 2.25-2.25V6.75A2.25 2.25 0 0 0 19.5 4.5h-15a2.25 2.25 0 0 0-2.25 2.25v10.5A2.25 2.25 0 0 0 4.5 19.5Z"/>',
  'h-lock': '<path d="M16.5 10.5V6.75a4.5 4.5 0 1 0-9 0v3.75m-.75 11.25h10.5a2.25 2.25 0 0 0 2.25-2.25v-6.75a2.25 2.25 0 0 0-2.25-2.25H6.75a2.25 2.25 0 0 0-2.25 2.25v6.75a2.25 2.25 0 0 0 2.25 2.25Z"/>',
  'h-chart': '<path d="M3 13.125C3 12.504 3.504 12 4.125 12h2.25c.621 0 1.125.504 1.125 1.125v6.75C7.5 20.496 6.996 21 6.375 21h-2.25A1.125 1.125 0 0 1 3 19.875v-6.75ZM9.75 8.625c0-.621.504-1.125 1.125-1.125h2.25c.621 0 1.125.504 1.125 1.125v11.25c0 .621-.504 1.125-1.125 1.125h-2.25a1.125 1.125 0 0 1-1.125-1.125V8.625ZM16.5 4.125c0-.621.504-1.125 1.125-1.125h2.25C20.496 3 21 3.504 21 4.125v15.75c0 .621-.504 1.125-1.125 1.125h-2.25a1.125 1.125 0 0 1-1.125-1.125V4.125Z"/>',
  'h-arrows': '<path d="M7.5 21 3 16.5m0 0L7.5 12M3 16.5h13.5m0-13.5L21 7.5m0 0L16.5 12M21 7.5H7.5"/>',
  'h-doc-text': '<path d="M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m0 12.75h7.5m-7.5 3H12M10.5 2.25H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z"/>',
  'h-mail': '<path d="M21.75 6.75v10.5a2.25 2.25 0 0 1-2.25 2.25h-15a2.25 2.25 0 0 1-2.25-2.25V6.75m19.5 0A2.25 2.25 0 0 0 19.5 4.5h-15a2.25 2.25 0 0 0-2.25 2.25m19.5 0v.243a2.25 2.25 0 0 1-1.07 1.916l-7.5 4.615a2.25 2.25 0 0 1-2.36 0L3.32 8.91a2.25 2.25 0 0 1-1.07-1.916V6.75"/>',
  'h-user': '<path d="M15.75 6a3.75 3.75 0 1 1-7.5 0 3.75 3.75 0 0 1 7.5 0ZM4.501 20.118a7.5 7.5 0 0 1 14.998 0A17.933 17.933 0 0 1 12 21.75c-2.676 0-5.216-.584-7.499-1.632Z"/>',
  'h-bell': '<path d="M14.857 17.082a23.848 23.848 0 0 0 5.454-1.31A8.967 8.967 0 0 1 18 9.75V9A6 6 0 0 0 6 9v.75a8.967 8.967 0 0 1-2.312 6.022c1.733.64 3.56 1.085 5.455 1.31m5.714 0a24.255 24.255 0 0 1-5.714 0m5.714 0a3 3 0 1 1-5.714 0"/>',
  'h-moon': '<path d="M21.752 15.002A9.72 9.72 0 0 1 18 15.75c-5.385 0-9.75-4.365-9.75-9.75 0-1.33.266-2.597.748-3.752A9.753 9.753 0 0 0 3 11.25C3 16.635 7.365 21 12.75 21a9.753 9.753 0 0 0 9.002-5.998Z"/>',
  'h-funnel': '<path d="M12 3c2.755 0 5.455.232 8.083.678.533.09.917.556.917 1.096v1.044a2.25 2.25 0 0 1-.659 1.591l-5.432 5.432a2.25 2.25 0 0 0-.659 1.591v2.927a2.25 2.25 0 0 1-1.244 2.013L9.75 21v-6.568a2.25 2.25 0 0 0-.659-1.591L3.659 7.409A2.25 2.25 0 0 1 3 5.818V4.774c0-.54.384-1.006.917-1.096A48.32 48.32 0 0 1 12 3Z"/>',
  'h-search': '<path d="m21 21-5.197-5.197m0 0A7.5 7.5 0 1 0 5.196 5.196a7.5 7.5 0 0 0 10.607 10.607Z"/>',
  'h-paper': '<path d="m18.375 12.739-7.693 7.693a4.5 4.5 0 0 1-6.364-6.364l10.94-10.94A3 3 0 1 1 19.5 7.372L8.552 18.32m.009-.01-.01.01m5.699-9.941-7.81 7.81a1.5 1.5 0 0 0 2.112 2.13"/>',
  'h-archive': '<path d="m20.25 7.5-.625 10.632a2.25 2.25 0 0 1-2.247 2.118H6.622a2.25 2.25 0 0 1-2.247-2.118L3.75 7.5M10 11.25h4M3.375 7.5h17.25c.621 0 1.125-.504 1.125-1.125v-1.5c0-.621-.504-1.125-1.125-1.125H3.375c-.621 0-1.125.504-1.125 1.125v1.5c0 .621.504 1.125 1.125 1.125Z"/>',
  'h-send': '<path d="M6 12 3.269 3.125A59.769 59.769 0 0 1 21.485 12 59.768 59.768 0 0 1 3.27 20.875L5.999 12Zm0 0h7.5"/>',
  'h-cash': '<path d="M2.25 18.75a60.07 60.07 0 0 1 15.797 2.101c.727.198 1.453-.342 1.453-1.096V18.75M3.75 4.5v.75A.75.75 0 0 1 3 6h-.75m0 0v-.375c0-.621.504-1.125 1.125-1.125H20.25M2.25 6v9m18-10.5v.75c0 .414.336.75.75.75h.75m-1.5-1.5h.375c.621 0 1.125.504 1.125 1.125v9.75c0 .621-.504 1.125-1.125 1.125h-.375m1.5-1.5H21a.75.75 0 0 0-.75.75v.75m0 0H3.75m0 0h-.375a1.125 1.125 0 0 1-1.125-1.125V15m1.5 1.5v-.75A.75.75 0 0 0 3 15h-.75M15 10.5a3 3 0 1 1-6 0 3 3 0 0 1 6 0Zm3 0h.008v.008H18V10.5Zm-12 0h.008v.008H6V10.5Z"/>',
  'h-calc': '<path d="M15.75 15.75V18m-7.5-6.75h.008v.008H8.25v-.008Zm0 2.25h.008v.008H8.25V13.5Zm0 2.25h.008v.008H8.25v-.008Zm0 2.25h.008v.008H8.25V18Zm2.498-6.75h.007v.008h-.007v-.008Zm0 2.25h.007v.008h-.007V13.5Zm0 2.25h.007v.008h-.007v-.008Zm0 2.25h.007v.008h-.007V18Zm2.504-6.75h.008v.008h-.008v-.008Zm0 2.25h.008v.008h-.008V13.5Zm0 2.25h.008v.008h-.008v-.008Zm0 2.25h.008v.008h-.008V18Zm2.498-6.75h.008v.008h-.008v-.008Zm0 2.25h.008v.008h-.008V13.5ZM8.25 6h7.5v2.25h-7.5V6ZM12 2.25c-1.892 0-3.758.11-5.593.322C5.307 2.7 4.5 3.65 4.5 4.757V19.5a2.25 2.25 0 0 0 2.25 2.25h10.5a2.25 2.25 0 0 0 2.25-2.25V4.757c0-1.108-.806-2.057-1.907-2.185A48.507 48.507 0 0 0 12 2.25Z"/>',
  'h-reply': '<path d="M9 15 3 9m0 0 6-6M3 9h12a6 6 0 0 1 0 12h-3"/>',
  'h-arrowr': '<path d="M13.5 4.5 21 12m0 0-7.5 7.5M21 12H3"/>',
  'h-sparkles': '<path d="M9.813 15.904 9 18.75l-.813-2.846a4.5 4.5 0 0 0-3.09-3.09L2.25 12l2.846-.813a4.5 4.5 0 0 0 3.09-3.09L9 5.25l.813 2.846a4.5 4.5 0 0 0 3.09 3.09L15.75 12l-2.846.813a4.5 4.5 0 0 0-3.09 3.09ZM18.259 8.715 18 9.75l-.259-1.035a3.375 3.375 0 0 0-2.455-2.456L14.25 6l1.036-.259a3.375 3.375 0 0 0 2.455-2.456L18 2.25l.259 1.035a3.375 3.375 0 0 0 2.456 2.456L21.75 6l-1.035.259a3.375 3.375 0 0 0-2.456 2.456Z"/>',
});
const hi = (n, s = 24) => `<svg class="i" width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICONS['h-' + n] || ICONS[n] || ''}</svg>`;

/* ------------------------------------------------------------------ boîte à outils (composants de Filament) */
const fiBadge = (t, c = 'gray') => `<span class="fi-badge ${c}">${t}</span>`;
function fiBtn(lab, a, data = {}, o = {}) {
  return `<button type="${o.submit ? 'submit' : 'button'}" class="fi-btn ${o.c || ''} ${o.sz || ''}"${a ? ` data-a="${a}"` : ''} ${dataAttrs(data)}${o.form ? ` form="${o.form}"` : ''}${o.dis ? ' disabled' : ''}${o.title ? ` title="${esc(o.title)}"` : ''}>${o.icon ? hi(o.icon, 20) : ''}${lab}</button>`;
}
const fiGo = (lab, r, o = {}) => fiBtn(lab, 'go', { r }, o);
function fiLink(lab, a, data = {}, o = {}) { return `<button type="button" class="fi-lk ${o.c || ''}" data-a="${a}" ${dataAttrs(data)}>${o.icon ? hi(o.icon, 16) : ''}${lab}</button>`; }
const fiGoLink = (lab, r, o = {}) => fiLink(lab, 'go', { r }, o);
function fiPage(title, body, o = {}) {
  const bc = o.bc ? `<nav class="fi-bc" aria-label="Fil d’Ariane">${o.bc.map(([l, r], i) => (i ? hi('chev', 16) : '') + (r ? `<button data-a="go" data-r="${esc(JSON.stringify(r))}">${esc(l)}</button>` : `<span>${esc(l)}</span>`)).join('')}</nav>` : '';
  return `${o.pre || ''}<header class="fi-hd"><div class="tt">${bc}<h1>${title}</h1>${o.sub ? `<p class="sh">${o.sub}</p>` : ''}</div>${o.acts ? `<div class="acts">${o.acts}</div>` : ''}</header><div class="fi-stack">${body}</div>`;
}
function fiSec(h, body, o = {}) {
  const hd = h || o.d || o.acts ? `<div class="sh2"><div class="tt">${h ? `<h3>${h}</h3>` : ''}${o.d ? `<p>${o.d}</p>` : ''}</div>${o.acts ? `<div class="acts">${o.acts}</div>` : ''}</div>` : '';
  return `<section class="fi-sec ${hd ? '' : 'nohd'} ${o.cls || ''}"${o.id ? ` id="${o.id}"` : ''}${o.attr ? ' ' + o.attr : ''}>${hd}<div class="sb">${body}</div></section>`;
}
/* champs : chacun rend un bloc .fi-fld */
const fLab = (l, req) => l ? `<span class="lb">${l}${req ? '<sup aria-hidden="true">*</sup>' : ''}</span>` : '';
const fHelp = h => h ? `<span class="hp">${h}</span>` : '';
const attrs = o => `${o.i ? ` data-i="${o.i}"` : ''}${o.c ? ` data-c="${o.c}"` : ''}${o.dis ? ' disabled' : ''}${o.req ? ' required' : ''}${o.id ? ` id="${o.id}"` : ''}`;
const fx = {
  text(n, l, o = {}) { return `<label class="fi-fld ${o.full ? 'full' : ''}">${fLab(l, o.req)}<span class="fi-in ${o.dis ? 'dis' : ''}"><input name="${n}" type="${o.type || 'text'}" value="${esc(o.val == null ? '' : o.val)}"${o.ph ? ` placeholder="${esc(o.ph)}"` : ''}${o.max ? ` maxlength="${o.max}"` : ''}${o.mode ? ` inputmode="${o.mode}"` : ''}${o.list ? ` list="${o.list}"` : ''}${o.min ? ` min="${o.min}"` : ''}${o.maxd ? ` max="${o.maxd}"` : ''}${o.up ? ' style="text-transform:uppercase"' : ''} autocomplete="${o.auto || 'off'}"${attrs(o)}>${o.sfx ? `<span class="sfx">${o.sfx}</span>` : ''}</span>${fHelp(o.help)}${o.after || ''}</label>`; },
  sel(n, l, opts, o = {}) {
    const one = ([v, t]) => `<option value="${esc(v)}"${String(v) === String(o.val == null ? '' : o.val) ? ' selected' : ''}>${esc(t)}</option>`;
    const body = Array.isArray(opts) ? opts.map(one).join('') : Object.entries(opts).map(([g, L]) => L.length ? `<optgroup label="${esc(g)}">${L.map(one).join('')}</optgroup>` : '').join('');
    return `<label class="fi-fld ${o.full ? 'full' : ''}">${fLab(l, o.req)}<span class="fi-in ${o.dis ? 'dis' : ''}"><select name="${n}"${attrs(o)}>${o.ph ? `<option value="">${esc(o.ph)}</option>` : ''}${body}</select></span>${fHelp(o.help)}</label>`;
  },
  ta(n, l, o = {}) { return `<label class="fi-fld full">${fLab(l, o.req)}<span class="fi-in"><textarea name="${n}" rows="${o.rows || 3}"${o.max ? ` maxlength="${o.max}"` : ''}${o.ph ? ` placeholder="${esc(o.ph)}"` : ''}${attrs(o)}>${esc(o.val || '')}</textarea></span>${fHelp(o.help)}</label>`; },
  chk(n, l, o = {}) { return `<div class="fi-fld ${o.full === false ? '' : 'full'}"><label class="fi-chk"><input type="checkbox" name="${n}" value="1"${o.on ? ' checked' : ''}${attrs(o)}><span>${l}</span></label>${fHelp(o.help)}</div>`; },
  tg(n, l, o = {}) { return `<div class="fi-fld full"><label class="fi-tg"><input type="checkbox" name="${n}" value="1"${o.on ? ' checked' : ''}${attrs(o)}><span class="sw" aria-hidden="true"></span><span>${l}</span></label>${fHelp(o.help)}</div>`; },
  radio(n, l, opts, o = {}) { return `<fieldset class="fi-fld full" style="border:0;padding:0;margin:0">${l ? `<legend class="lb" style="font-size:14px;font-weight:500;line-height:24px;margin-bottom:8px">${l}${o.req ? '<sup style="color:var(--da600)">*</sup>' : ''}</legend>` : ''}<div class="fi-rad">${opts.map(([v, t, s]) => `<label><input type="radio" name="${n}" value="${esc(v)}"${String(v) === String(o.val) ? ' checked' : ''}${o.c ? ` data-c="${o.c}"` : ''}${o.dis ? ' disabled' : ''}><span>${t}${s ? `<small>${s}</small>` : ''}</span></label>`).join('')}</div>${fHelp(o.help)}</fieldset>`; },
  cbl(n, l, opts, o = {}) { const vals = o.vals || []; return `<fieldset class="fi-fld full" style="border:0;padding:0;margin:0">${l ? `<legend class="lb" style="font-size:14px;font-weight:500;line-height:24px;margin-bottom:8px">${l}</legend>` : ''}<div class="fi-cbl" style="--cols:${o.cols || 1}">${opts.map(([v, t]) => `<label class="fi-chk n"><input type="checkbox" name="${n}" value="${esc(v)}"${vals.includes(v) ? ' checked' : ''}${o.dis ? ' disabled' : ''}><span>${esc(t)}</span></label>`).join('')}</div>${fHelp(o.help)}</fieldset>`; },
  ph(l, content, o = {}) { return `<div class="fi-fld ${o.full ? 'full' : ''}">${fLab(l)}<div class="fi-ro">${content}</div>${fHelp(o.help)}</div>`; },
  file(n, l, o = {}) { return `<div class="fi-fld full">${fLab(l, o.req)}<label class="fi-file"><input type="file" name="${n}" accept="${o.accept || '.pdf,.jpg,.jpeg,.png'}" data-c="fifile"><span>${o.cur ? `<span class="fn">${esc(o.cur)}</span>` : ''}Glissez-déposez vos fichiers ou <b>Parcourir</b></span></label>${fHelp(o.help)}</div>`; },
  grid(cols, ...f) { return `<div class="fi-grid full" style="--cols:${cols}">${f.join('')}</div>`; },
  hid(n, v) { return `<input type="hidden" name="${n}" value="${esc(v == null ? '' : v)}">`; },
};
CH.fifile = affichage(el => { const f = el.files && el.files[0], box = el.closest('.fi-file'); if (!f || !box) return; let s = box.querySelector('.fn'); if (!s) { s = document.createElement('span'); s.className = 'fn'; box.querySelector('span').prepend(s); } s.textContent = f.name; });
/* fenêtre (modal) : en-tête, description, champs, actions du pied */
function fiModal(o) {
  const id = 'f-' + (o.f || 'x');
  const foot = o.foot != null ? o.foot : `${o.f ? `<button type="submit" class="fi-btn ${o.sc || ''}" form="${id}">${o.submit || 'Enregistrer'}</button>` : ''}<button type="button" class="fi-btn gray" data-a="mclose">${o.cancel || 'Annuler'}</button>`;
  const head = `${o.icon ? `<div class="cicon ${o.ic || ''}">${hi(o.icon, 24)}</div>` : ''}<h2>${o.h}</h2>`;
  const body = o.f ? `<form data-f="${o.f}" id="${id}" class="fi-form" novalidate>${Object.entries(o.hid || {}).map(([k, v]) => fx.hid(k, v)).join('')}${o.body || ''}</form>` : (o.body || '');
  $('#modal').innerHTML = `<div class="ov" data-a="mclose-bg"><div class="mod fi-mod ${o.w || 'w2'} ${o.icon ? 'conf' : ''}" role="dialog" aria-modal="true" aria-label="${esc(o.h.replace(/<[^>]+>/g, ''))}"><div class="mh">${o.icon ? `<div style="width:100%">${head}</div>` : head}<button class="ib" data-a="mclose" aria-label="Fermer" style="${o.icon ? 'position:absolute;right:16px;top:16px' : ''}">${hi('x', 20)}</button></div>${o.d ? `<p class="mdesc">${o.d}</p>` : ''}${body ? `<div class="mb">${body}</div>` : '<div style="height:24px"></div>'}<div class="mf">${foot}</div></div></div>`;
  const m = $('#modal .mod'); if (o.icon) m.style.position = 'relative';
}
/* confirmation (requiresConfirmation de Filament) */
function fiConfirm(o) { fiModal(Object.assign({ w: 'sm', icon: o.icon || 'h-ok', submit: o.submit || 'Confirmer' }, o)); }
/* notification de Filament */
function fiNotify(title, c = 'success', body = '') {
  messagesDuCompteQuiRegarde();
  const icn = { success: 'h-ok', danger: 'h-x', warning: 'h-warn', info: 'h-info' }[c] || 'h-info';
  const el = document.createElement('div'); el.className = 'toast fi-nt ' + c; el.innerHTML = hi(icn.slice(2), 24) + `<div>${title}${body ? `<small>${body}</small>` : ''}</div>`;
  $('#toasts').appendChild(el); setTimeout(() => el.classList.add('out'), 4200); setTimeout(() => el.remove(), 4700);
}
/* tableau de Filament */
function fiTable(o) {
  const cols = o.cols, rows = o.rows || [];
  const tb = (o.h || o.acts || o.search) ? `<div class="tb"><div class="hd">${o.h ? `<h3>${o.h}</h3>` : ''}${o.d ? `<p class="xs" style="margin:2px 0 0;color:var(--tx3);font-size:14px">${o.d}</p>` : ''}</div>${o.acts ? `<div class="ha">${o.acts}</div>` : ''}${o.search ? `<label class="srch">${hi('search', 20)}<input type="search" placeholder="Rechercher" aria-label="Rechercher" data-i="fisearch"></label>` : ''}${o.filters ? `<button type="button" class="ib" title="Filtres" aria-label="Filtres" data-a="fifilt">${hi('funnel', 20)}</button>` : ''}</div>` : '';
  if (!rows.length) return `<div class="fi-ta"${o.id ? ` id="${o.id}"` : ''}>${tb}<div class="em"><span class="ico">${hi(o.eicon || 'x', 24)}</span><h4>${o.empty || 'Aucun résultat'}</h4>${o.emptyD ? `<p>${o.emptyD}</p>` : ''}</div></div>`;
  const th = cols.map(c => `<th class="${c.c || ''}">${c.h}</th>`).join('') + (o.ra ? '<th><span class="sr">Actions</span></th>' : '');
  const tr = rows.map((r, i) => `<tr${o.rowCls ? ` class="${o.rowCls(r) || ''}"` : ''}${o.rowAttr ? ' ' + o.rowAttr(r) : ''} data-s="${esc((o.key ? o.key(r) : cols.map(c => (typeof c.s === 'function' ? c.s(r) : '')).join(' ')).toLowerCase())}">${cols.map(c => `<td class="${c.c || ''}">${c.k(r, i)}</td>`).join('')}${o.ra ? `<td><div class="ra">${o.ra(r, i)}</div></td>` : ''}</tr>`).join('');
  const n = rows.length;
  const ft = o.foot === false ? '' : `<div class="ft"><span>Affichage de 1 à ${n} sur ${n} résultat${n > 1 ? 's' : ''}</span>${o.per ? `<label style="display:flex;align-items:center;gap:8px">par page <span class="fi-in" style="display:inline-flex"><select aria-label="Par page"><option>${o.per}</option></select></span></label>` : ''}</div>`;
  return `<div class="fi-ta"${o.id ? ` id="${o.id}"` : ''}>${tb}<div class="tw"><table><thead><tr>${th}</tr></thead><tbody>${tr}</tbody></table></div>${ft}</div>`;
}
I.fisearch = affichage(el => { const q = pnorm(el.value.trim()); el.closest('.fi-ta').querySelectorAll('tbody tr').forEach(tr => { tr.hidden = !!q && !pnorm(tr.textContent).includes(q); }); });
A.fifilt = affichage(() => fiNotify('Les filtres de cette liste sont ceux de PILIQI ; dans la maquette, utilisez la recherche.', 'info'));
/* liste d'informations (infolist) */
function fiIl(items, cols = 2) { return `<dl class="fi-il" style="--cols:${cols}">${items.filter(Boolean).map(([l, v, ph]) => `<div><dt>${l}</dt><dd>${v == null || v === '' ? `<span class="ph">${ph || '—'}</span>` : v}</dd></div>`).join('')}</dl>`; }
/* les encadrés « proposé » sont des annotations de travail : la construction publique (build.py --publique, PUBLIQUE) les retire */
const fiProp = (t) => (PUBLIQUE ? '' : `<div class="fi-prop">${hi('sparkles', 20)}<div>${t}</div></div>`);
/* champs lus dans un formulaire */
const fval = (f, k) => (f.get(k) || '').toString().trim();
const fall = (f, k) => f.getAll(k).map(String);
function fiRefuse(msg, c = 'danger') { fiNotify(esc(msg), c); return false; }

/* ------------------------------------------------------------------ montants à la française */
const enEuros = c => (c < 0 ? '-' : '') + n2(Math.abs(c || 0)).replace(/^-/, '') + ' €';
const MOISL = MOIS;
const nomDuMois = ym_ => MOIS[+ym_.slice(5, 7) - 1] + ' ' + ym_.slice(0, 4);
const apresDe = s => (/^[aeiouyàâéèêëîïôöûüh]/i.test(s) ? 'd’' : 'de ') + s;
const ABR = ['Janv.', 'Févr.', 'Mars', 'Avr.', 'Mai', 'Juin', 'Juil.', 'Août', 'Sept.', 'Oct.', 'Nov.', 'Déc.'];
const ucf = s => s ? s.charAt(0).toUpperCase() + s.slice(1) : s;
const centimes = s => { const t = String(s == null ? '' : s).replace(/[\s  €]/g, '').replace(',', '.'); if (!t) return null; const v = Number(t); return isFinite(v) ? Math.round(v * 100) : NaN; };
const saisieEuros = c => c == null ? '' : (c / 100).toFixed(2).replace('.', ',');

/* ------------------------------------------------------------------ panneaux : qui ouvre quoi (voir SocietePolicy, CabinetPanelProvider) */
/* l'espace de la société n'est ouvert qu'au propriétaire et aux administrateurs ; responsables et vendeurs n'ont que leur établissement */
const realSoc = d => !!(DOS[d] && DOS[d].shop);
const peutAdministrer = () => ['prop', 'admin', 'adminp'].includes(perimetre().role);
const estProprietaire = () => perimetre().role === 'prop';
const gereLesParametres = () => ['prop', 'admin'].includes(perimetre().role);
/** La session d'un compte d'une société est dans le panneau d'un établissement (espace « etablissement » : à la connexion d'un membre, ou par espace.ouvrir). */
const dansLePanneauDUnEtablissement = () => { const p = qui(); return p !== null && p.sp === 'soc' && p.espace === 'etablissement'; };
/**
 * Le panneau d'une route : 'cab' (espace du cabinet), 'etab' (panneau d'un établissement), 'soc' ou 'socp' (espace de la
 * société), ou 'hors-espace' : une page de l'espace de la société demandée dans le panneau d'un établissement, qui ne
 * s'ouvre pas (pageNonOuverte) et ne montre ni la page ni le menu de la société.
 */
function panelOf(per, r) {
  const p = personne(per);
  if (p.sp === 'cab') return 'cab';
  if (dansLePanneauDUnEtablissement() && !(r && r.v === 'm')) return 'hors-espace';
  if (societeSansDossierM1()) return 'soc';
  if (r && r.v === 'm') return 'etab';
  if (!realSoc(p.d)) return 'socp';
  return ['resp', 'vend'].includes(p.role) ? 'etab' : 'soc';
}
function etabsVus(d) { const sc = perimetre(), all = ETABS[d] || []; return all.filter(m => !sc.mgs || sc.mgs.includes(m[0])); }
function home(per) {
  const p = personne(per);
  if (p.sp === 'soc' && realSoc(p.d) && ['resp', 'vend'].includes(p.role)) return { v: 'm', g: (p.mgs || [])[0] || ((ETABS[p.d] || [])[0] || [])[0], t: 'dash' };
  if (p.sp === 'soc') return { v: 'acc' };
  if (per === 'sarah') return { v: 'dos', d: '0427', t: 'paie' };
  if (per === 'marc') return { v: 'jur' };
  return { v: 'home' };
}
function render() {
  messagesDuCompteQuiRegarde();
  regNew();
  const p = qui();
  const r = route();
  const pan = panelOf(S.per, r);
  document.body.dataset.sp = pan === 'etab' || pan === 'hors-espace' ? 'etab' : p.sp;
  const rk = JSON.stringify([S.per, r]), same = rk === lastRK, y = window.scrollY;
  lastRK = rk; markSeen(r);
  let body;
  try { body = pan === 'cab' ? viewCab(r) : pan === 'hors-espace' ? pageNonOuverte() : pan === 'etab' && typeof viewEtab === 'function' ? viewEtab(r) : viewSoc(r); }
  catch (err) { body = repliDuRendu(err); }
  $('#app').innerHTML = band() + topbar() + `<div class="shell"><nav class="side" id="side" aria-label="Menu principal">${sidebar(r)}</nav><div class="scrim" data-a="navclose"></div><main class="main" id="main">${body}</main></div>`;
  renderTour();
  document.querySelectorAll('.gcw').forEach(w => { const on = w.querySelector('th.on'); if (on && on.offsetLeft + on.offsetWidth > w.clientWidth) w.scrollLeft = on.offsetLeft - 170; });
  document.body.classList.toggle('tour-open', !!S.tourOpen);
  if (same) window.scrollTo(0, y); else window.scrollTo(0, 0);
  if (S.scrollTo) { const el = document.getElementById(S.scrollTo); S.scrollTo = null; if (el) setTimeout(() => el.scrollIntoView({ block: 'start' }), 20); }
  save();
}
function topbar() {
  const p = qui(), n = unread().length, r = route(), pan = panelOf(S.per, r);
  const ctx = pan === 'cab' ? 'Espace du cabinet' : pan === 'etab' || pan === 'hors-espace' ? 'Établissement' : pan === 'socp' ? 'Espace client (proposé)' : 'Administration de la société';
  return `<header class="top">
  <button class="ib ham" data-a="nav" aria-label="Ouvrir le menu">${ic('menu')}</button>
  <div class="brand"><span class="logo" aria-hidden="true">P</span><span class="bn">PILIQI</span><span class="bctx">${ctx}</span></div>
  <button class="srch" data-a="palette">${ic('search', 16)}<span>Rechercher</span><kbd>Ctrl K</kbd></button>
  <span class="sp"></span>
  <button class="ib bell" data-a="notifs" aria-label="Notifications">${hi('bell', 24)}${n ? `<span class="badge">${n}</span>` : ''}</button>
  <button class="who" data-a="umenu" aria-label="Menu du compte">${av(S.per)}<span class="who-t"><b>${esc(p.n)}</b><small>${esc(p.r)}</small></span>${ic('down', 14)}</button>
  </header>`;
}
/* menu du compte : celui de chaque panneau (userMenuItems) ; dans le panneau d'un établissement ouvert par la session
   (dansLePanneauDUnEtablissement), ni « Administration de la société » ni aucun autre établissement */
A.umenu = affichage((ds, el) => {
  const p = qui(), r = route(), pan = panelOf(S.per, r), items = [], dansLePanneau = dansLePanneauDUnEtablissement();
  if (!dansLePanneau && (pan === 'soc' || (pan === 'etab' && peutAdministrer()))) {
    const L = etabsVus(p.d);
    if (pan === 'soc' && L.length) items.push(`<div class="hd">Mes établissements</div>` + L.map(m => `<button data-a="go" data-r="${esc(JSON.stringify({ v: 'm', g: m[0], t: 'dash' }))}">${hi('store', 20)}${esc(m[1])} (${esc(m[0])})</button>`).join(''));
    if (pan === 'etab') items.push(`<button data-a="go" data-r="${esc(JSON.stringify({ v: 'acc' }))}">${hi('office', 20)}Administration de la société</button>`);
  }
  if (pan === 'etab' && !dansLePanneau) {
    const L = etabsVus(p.d).filter(m => m[0] !== r.g);
    if (L.length) items.push(`<div class="hd">Changer d’établissement</div>` + L.map(m => `<button data-a="go" data-r="${esc(JSON.stringify({ v: 'm', g: m[0], t: 'dash' }))}">${hi('store', 20)}${esc(m[1])} (${esc(m[0])})</button>`).join(''));
  }
  items.push(`<button data-a="theme">${hi('moon', 20)}Thème clair ou sombre</button>`);
  items.push(`<button data-a="who">${hi('users', 20)}Changer de personne (démonstration)</button>`);
  items.push(`<button data-a="umout">${hi('logout', 20)}Déconnexion</button>`);
  openPop(`<div class="pop-h">${esc(p.n)}<small style="display:block;font-weight:400;color:var(--tx3)">${esc(p.r)}</small></div><div class="fi-ddl">${items.join('<div class="sep"></div>')}</div>`, el, 'wide');
});
A.umout = affichage(() => { closePop(); fiNotify('Déconnexion : dans la maquette, choisissez une autre personne dans « Qui regarde ».', 'info'); });

/* ------------------------------------------------------------------ menu latéral */
function sidebar(r) {
  const pan = panelOf(S.per, r);
  if (pan === 'cab') return sideCab(r);
  if (pan === 'hors-espace') return menuDuPanneauDeLaSession();
  if (pan === 'etab' && typeof sideEtab === 'function') return sideEtab(r);
  return pan === 'socp' ? sideSocProp(r) : sideSoc(r);
}
const fiNav = (lab, icon, rt, cur, badge = 0) => navItem(lab, 'h-' + icon, rt, cur, badge);
/**
 * Le menu du panneau d'un établissement quand la route n'en est pas une (page de la société demandée) : celui de
 * l'établissement de la session, jamais celui de la société ; aucun pour une société dont les écrans de l'établissement
 * ne sont pas encore rebranchés (societeSansDossierM1).
 */
function menuDuPanneauDeLaSession() {
  const p = qui();
  if (p.etabCode === null || !realSoc(p.d) || typeof sideEtab !== 'function') return '';
  return sideEtab({ v: 'm', g: p.etabCode, t: 'dash' });
}
function sideSoc(r) {
  if (societeSansDossierM1()) return dansLePanneauDUnEtablissement() ? '' : menuSansDossierM1(r);
  const p = qui(), d = p.d, D = DOS[d], sc = perimetre();
  const ten = `<button class="fi-ten" data-a="go" data-r="${esc(JSON.stringify({ v: 'acc' }))}"><span class="tav">${esc(rsoc(d).slice(0, 2))}</span><span style="min-width:0"><b>${esc(rsoc(d))}</b><small>SIREN ${esc(D.siren)}</small></span></button>`;
  let h = ten + fiNav('Tableau de bord', 'home', { v: 'acc' }, r);
  if (estProprietaire()) h += fiNav('Cabinet comptable', 'briefcase', { v: 's', t: 'cab' }, r);
  h += fiNav('Comptes', 'users', { v: 'soc', t: 'roles' }, r);
  h += fiNav('Vérification', 'shield', { v: 's', t: 'verif' }, r);
  if (gereLesParametres()) h += fiNav('Identité', 'id', { v: 'soc', t: 'id' }, r);
  h += fiNav('Établissements', 'store', { v: 'soc', t: 'etabs' }, r);
  if (gereLesParametres()) h += fiNav('Paramètres fiscaux', 'scale', { v: 's', t: 'fisc' }, r);
  h += fiNav('Les caisses', 'banknotes', { v: 's', t: 'caisses' }, r);
  h += fiNav('Charges', 'receipt', { v: 'fin', t: 'charges' }, r);
  if (accesCreditTva(d, 'soc')) h += fiNav('TVA', 'scale', { v: 'fin', t: 'tva' }, r);
  h += fiNav('Télécharger les documents', 'download', { v: 's', t: 'dl' }, r);
  if (estProprietaire()) h += fiNav('Journal d’audit', 'clipboard', { v: 'soc', t: 'audit' }, r);
  /* ajouts du cahier des charges : le travail avec le cabinet, proposé */
  if (sc.cab) {
    const L = S.L[d], linked = L.st === 'liee', todo = S.req.filter(q => q.d === d && q.st === 'open').length;
    const unreadMsg = S.msg.filter(m => m.d === d && personne(m.by) && personne(m.by).sp === 'cab' && !(S.rd['msg:' + S.per] || []).includes(m.id)).length;
    h += `<div class="ng prop">Avec votre cabinet ${fiBadge('proposé', 'primary')}</div>`;
    h += navItem('Vue d’ensemble', 'eye', { v: 'mc', t: 'over' }, r);
    if (linked) {
      h += navItem('À faire', 'check', { v: 'mc', t: 'todo' }, r, todo) + navItem('Messages', 'chat', { v: 'mc', t: 'msg' }, r, unreadMsg) + navItem('Documents', 'file', { v: 'mc', t: 'docs' }, r);
      h += (accesCreditTva(d, 'soc') ? '' : navItem('TVA', 'scale', { v: 'fin', t: 'tva' }, r)) + navItem('Banque', 'bank', { v: 'mc', t: 'banque' }, r) + navItem('Comptabilité', 'book', { v: 'mc', t: 'compta' }, r) + navItem('Déclarations', 'receipt', { v: 'mc', t: 'decl' }, r);
      if ((SEED.REG[d] || []).length && sc.stock) h += navItem('Registres et occasions', 'brief', { v: 'fin', t: 'stock' }, r, stockAlerts(d, 'soc'));
      h += navItem('Trésorerie', 'chart', { v: 'fin', t: 'treso' }, r) + navItem('Juridique', 'gavel', { v: 'mc', t: 'jur' }, r) + navItem('Mission et honoraires', 'brief', { v: 'mc', t: 'mission' }, r);
      h += navItem('Le dossier vu par le cabinet', 'eye', { v: 'mir' }, r);
    }
    h += navItem('Liaison et partage', 'link', { v: 'mc', t: 'liaison' }, r);
    h += `<p class="fi-sidenote">Ces écrans n’existent pas encore dans PILIQI : ils sont proposés par le cahier des charges de l’espace cabinet. Les nombres n’y sont que dans la proposition : PILIQI n’en met aucun dans ses menus.</p>`;
  }
  return h;
}
const rsoc = d => (DOS[d].court || DOS[d].nom).toUpperCase();
/* le routeur de la société : écrans réels d’abord, ajouts proposés ensuite */
function viewSoc(r) {
  const p = qui(), d = p.d;
  if (societeSansDossierM1()) return viewSansDossierM1(r);
  if (!realSoc(d)) return ecranDuModule1(r) || viewSocProp(r);
  if (!peutAdministrer()) return pageNonOuverte();
  if (r.v === 'acc') return pgSocDash(d, r);
  if (r.v === 's') {
    switch (r.t) {
      case 'cab': return estProprietaire() ? pgSocCabinet(d, r) : fi403();
      case 'verif': return pgSocVerif(d, r);
      case 'fisc': return gereLesParametres() ? pgSocFisc(d, r) : fi403();
      case 'caisses': return pgSocCaisses(d, r);
      case 'dl': return pgTelecharger(d, r, 'soc');
    }
  }
  if (r.v === 'soc') {
    switch (r.t) {
      case 'roles': return r.x ? pgMembre(d, r) : pgComptes(d, r);
      case 'id': return gereLesParametres() ? pgSocId(d, r) : fi403();
      case 'etabs': return r.x === 'new' ? pgEtabNew() : r.x ? pgEtabFiche(r.x) : pgEtabs();
      case 'audit': return estProprietaire() ? (r.x != null ? pgAuditView(d, r) : pgAudit(d, r)) : fi403();
    }
  }
  if (r.v === 'fin' && r.t === 'charges') return pgCharges(d, r, 'soc');
  /* le reste : ajouts du cahier des charges, réservés au propriétaire et aux administrateurs de toute la société */
  const out = viewSocProp(r);
  return fiProp('<b>Écran proposé</b> par le cahier des charges de l’espace cabinet : il n’existe pas encore dans PILIQI.') + out;
}
/** Un écran de l'espace courant que le compte n'ouvre pas : la page d'un écran non ouvert (page.pas_ouverte), jamais « Accès refusé ». */
const fi403 = () => pageNonOuverte();
