/* Cas de la table notifications (regles.test.js). */
'use strict';

/** Une notification de Paule sous un identifiant neuf. */
const ligne = (ctx, surcharges = {}) => ({
  id: ctx.uuidFictif(40), type: 'App\\Notifications\\Bienvenue', notifiable_type: 'users', notifiable_id: ctx.ids.pA, data: { titre: 'Bienvenue' }, ...surcharges,
});

module.exports = {
  table: 'notifications',
  valide: (ctx) => ligne(ctx),
  regles: {
    notifications_pkey: {
      refusees: [
        { titre: 'l\'identifiant d\'une autre notification', ecrire: (tx, ctx) => tx.inserer('notifications', ligne(ctx, { id: ctx.uuidFictif(3) })) },
        { titre: 'l\'identifiant d\'une autre notification écrit en majuscules', ecrire: (tx, ctx) => tx.inserer('notifications', ligne(ctx, { id: ctx.uuidFictif(3).toUpperCase() })) },
      ],
      permises: [
        { titre: 'un identifiant neuf', ecrire: (tx, ctx) => tx.inserer('notifications', ligne(ctx)) },
        { titre: 'un identifiant neuf pour le même destinataire et le même texte', ecrire: (tx, ctx) => tx.inserer('notifications', ligne(ctx, { id: ctx.uuidFictif(41) })) },
      ],
    },
  },
};
