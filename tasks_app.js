CAB.lang = {"af":"/cab/lang.af.tasks.9f2cd18261ca.js","am":"/cab/lang.am.tasks.66d579eaa179.js","ar":"/cab/lang.ar.tasks.86f269fa5cb8.js","as":"/cab/lang.as.tasks.d050778adec9.js","az":"/cab/lang.az.tasks.e12459938f0d.js","bg":"/cab/lang.bg.tasks.ef5c093489a9.js","bn":"/cab/lang.bn.tasks.9b9572ea5c4b.js","cs":"/cab/lang.cs.tasks.995d5c3c95a9.js","da":"/cab/lang.da.tasks.76c60aa0724b.js","de":"/cab/lang.de.tasks.ea0bedd3314e.js","el":"/cab/lang.el.tasks.b5db34a0f7ed.js","es":"/cab/lang.es.tasks.633a5cb1e745.js","et":"/cab/lang.et.tasks.2d41853a3737.js","fa":"/cab/lang.fa.tasks.383e820636eb.js","fi":"/cab/lang.fi.tasks.514a4582a9bc.js","fr":"/cab/lang.fr.tasks.1b57a41878e3.js","gu":"/cab/lang.gu.tasks.95c84f590c9d.js","ha":"/cab/lang.ha.tasks.14be326cb78a.js","he":"/cab/lang.he.tasks.abbf35a174df.js","hi":"/cab/lang.hi.tasks.b5e4b8ccddbe.js","hr":"/cab/lang.hr.tasks.bbf9b8baad11.js","ht":"/cab/lang.ht.tasks.374c720489ab.js","hu":"/cab/lang.hu.tasks.0969ed14d492.js","hy":"/cab/lang.hy.tasks.e390c725abed.js","id":"/cab/lang.id.tasks.ef137e4ef424.js","ig":"/cab/lang.ig.tasks.ad4ed6d50126.js","is":"/cab/lang.is.tasks.96fb98370e4b.js","it":"/cab/lang.it.tasks.583289acec78.js","ja":"/cab/lang.ja.tasks.c88f80265b69.js","ka":"/cab/lang.ka.tasks.0ba7187cf260.js","kk":"/cab/lang.kk.tasks.900156efffc6.js","km":"/cab/lang.km.tasks.597ec3e49435.js","kn":"/cab/lang.kn.tasks.6b7ed99308a6.js","ko":"/cab/lang.ko.tasks.5a88fe51b71c.js","ky":"/cab/lang.ky.tasks.4c45706fc2fa.js","ln":"/cab/lang.ln.tasks.d43bc681849e.js","lo":"/cab/lang.lo.tasks.0b132bc09cf8.js","lt":"/cab/lang.lt.tasks.d345a0badf96.js","lv":"/cab/lang.lv.tasks.5a4e5948f8a1.js","mg":"/cab/lang.mg.tasks.e454de316be3.js","mk":"/cab/lang.mk.tasks.2f11f058d31c.js","ml":"/cab/lang.ml.tasks.83fdd84349d7.js","mn":"/cab/lang.mn.tasks.c733c2a902e1.js","mr":"/cab/lang.mr.tasks.99ab96545c75.js","ms":"/cab/lang.ms.tasks.865e975bd095.js","my":"/cab/lang.my.tasks.d5bb2291766c.js","ne":"/cab/lang.ne.tasks.f8b53704cea1.js","nl":"/cab/lang.nl.tasks.a9b708e347a5.js","no":"/cab/lang.no.tasks.76748461ce3b.js","om":"/cab/lang.om.tasks.02c83d0fc00e.js","or":"/cab/lang.or.tasks.e283ba5c6ea8.js","pa":"/cab/lang.pa.tasks.fa683c4bede0.js","pl":"/cab/lang.pl.tasks.f40f81bce226.js","ps":"/cab/lang.ps.tasks.acd27b8c882a.js","pt":"/cab/lang.pt.tasks.bfe222925ded.js","ro":"/cab/lang.ro.tasks.1ae45ce1eda7.js","ru":"/cab/lang.ru.tasks.0f4de17c185f.js","rw":"/cab/lang.rw.tasks.8430fffecfe8.js","sd":"/cab/lang.sd.tasks.10975728dfcd.js","si":"/cab/lang.si.tasks.3084c494f446.js","sk":"/cab/lang.sk.tasks.9e4d1f9269a5.js","sl":"/cab/lang.sl.tasks.b36f83595c40.js","so":"/cab/lang.so.tasks.fc4d765db1fc.js","sq":"/cab/lang.sq.tasks.909b7d309727.js","sr":"/cab/lang.sr.tasks.e1a620778cfb.js","sv":"/cab/lang.sv.tasks.3b213ee78349.js","sw":"/cab/lang.sw.tasks.82c4ae5a4f2d.js","ta":"/cab/lang.ta.tasks.eab648073988.js","te":"/cab/lang.te.tasks.16198d29a815.js","tg":"/cab/lang.tg.tasks.10e018d8da84.js","th":"/cab/lang.th.tasks.16f56a4dbca4.js","tk":"/cab/lang.tk.tasks.3baca04936c7.js","tl":"/cab/lang.tl.tasks.7a0fd2f16751.js","tr":"/cab/lang.tr.tasks.5c7125fa4087.js","ug":"/cab/lang.ug.tasks.c786a9c2c23f.js","uk":"/cab/lang.uk.tasks.1efbdcc0c33d.js","ur":"/cab/lang.ur.tasks.0f65765685d0.js","uz":"/cab/lang.uz.tasks.cd4566afef9b.js","vi":"/cab/lang.vi.tasks.e8486d4e5d81.js","yo":"/cab/lang.yo.tasks.746e13d9f2e5.js","zh":"/cab/lang.zh.tasks.c394abf16dfe.js","zu":"/cab/lang.zu.tasks.223f2d80ac14.js"};
const KIND = {
  follow: ['Follows', I.userp, (c) => pl(c, 'follow', 'follows')], subscribe: ['Subscriptions', I.userp, (c) => pl(c, 'subscription', 'subscriptions')], join: ['Joins', I.userp, (c) => pl(c, 'join', 'joins')],
  like: ['Likes', I.heart, (c) => pl(c, 'like', 'likes')], react: ['Reactions', I.smile, (c) => pl(c, 'reaction', 'reactions')], comment_custom: ['Custom comments', I.chat, (c) => pl(c, 'custom comment', 'custom comments')],
  vote: ['Votes', I.tasks, (c) => pl(c, 'vote', 'votes')], share: ['Shares', I.share, (c) => pl(c, 'share', 'shares')], retweet: ['Reposts', I.repeat, (c) => pl(c, 'repost', 'reposts')],
  comment: ['Comments', I.chat, (c) => pl(c, 'task', 'tasks')], view: ['Views', I.tasks, (c) => pl(c, 'task', 'tasks')], ads_view: ['Ad views', I.mega, (c) => pl(c, 'task', 'tasks')],
  bot_start: ['Bot starts', I.tasks, (c) => pl(c, 'task', 'tasks')], connection: ['Connections', I.userp, (c) => pl(c, 'task', 'tasks')], star: ['Stars', I.star, (c) => pl(c, 'task', 'tasks')],
  fork: ['Forks', I.layers, (c) => pl(c, 'task', 'tasks')], upvote: ['Upvotes', I.heart, (c) => pl(c, 'task', 'tasks')], other: ['Other tasks', I.tasks, (c) => pl(c, 'task', 'tasks')],
  favorite: ['Favorites', I.heart, (c) => pl(c, 'task', 'tasks')], repost: ['Music reposts', I.repeat, (c) => pl(c, 'task', 'tasks')], play: ['Plays', I.play, (c) => pl(c, 'task', 'tasks')],
  save: ['Saves', I.bookmark, (c) => pl(c, 'task', 'tasks')],
  visit: ['Visits', I.clock, (c) => pl(c, 'visit', 'visits')],
};
const KIND_AS = { comment_emoji: 'comment', comment_crypto: 'comment', comments: 'comment', view_rec: 'view', view_targeted: 'view', story_view: 'view', bot_ads_view: 'ads_view', search_ads_view: 'ads_view',
  friend: 'connection', join_vote: 'vote', like_rec: 'like', likes: 'like', reaction_rec: 'react', followers: 'follow', shazam: 'play',
  comment_like: 'like' };
const KIND_NET = { 'coub:repost': 'share', 'bluesky:repost': 'share' };
const kindKey = (a, net) => { const x = KIND_NET[net + ':' + a] || (/^visit_\d+$/.test(a) ? 'visit' : a); return KIND[x] ? x : KIND[KIND_AS[x]] ? KIND_AS[x] : 'other'; };
const kindOf = (a, net) => KIND[kindKey(a, net)];
const isCmt = (a) => String(a).startsWith('comment') && a !== 'comment_like';
const SHORT = NET_SHORT;
const isHandle = (t) => !!t && !t.includes('/');
const accAt = (k) => (['linkedin', 'facebook', 'odnoklassniki', 'boomplay', 'bilibili', 'niconico', 'bandcamp'].includes(k) ? '' : '@');
const isWide = () => window.matchMedia('(min-width:1232px)').matches;
const cnt = compact;
const OUT = 'target="_blank" rel="noopener noreferrer" referrerpolicy="no-referrer"';
const fill = (text, row, w, v) => T(String(text)).replace(/\{(\w+)\}/g, (m, k) => { const lim = () => (v && Number(v.limit)) || HOURLY[row.net + ':' + row.action] || 50, kd = () => kindOf(row.action, row.net);
  return k === 'limit' ? n(lim()) : k === 'kind' ? (kd() ? kd()[2](lim()) : pl(lim(), 'task', 'tasks')) : v && k in v ? v[k] : k === 'net' ? (w ? w.name(row.net) : row.net)
    : k === 'acc' ? '<bdi>' + accAt(row.net) + esc(taskAcc(row) || ME().name) + '</bdi>' : m; });
const dayLimitSay = (limit) => T('Daily limit reached') + ': ' + n(limit) + '.';
const hourLimitSay = (limit) => T('Hourly limit reached') + ': ' + n(limit) + '.';
const kindPausedSay = (row, w, wait) => TF('{kind} on {net} are paused for about {wait}.', { kind: T(kindOf(row.action, row.net)[0]), net: w ? w.name(row.net) : row.net, wait: wait });
function noteBox(m, row, w, opt) {
  const o = typeof opt === 'string' ? { intro: opt } : opt || {}, tone = m[0], list = Array.isArray(m[3]) ? m[3] : [], say = (x) => fill(x, row, w, o.v);
  return '<div class="note' + (tone ? ' ' + tone : '') + '">' + (tone === 'bad' || tone === 'warn' ? I.warn : I.info) + '<div>' + (m[1] ? '<b>' + say(m[1]) + '</b>' : '') + (o.quote ? '<p class="nq"><b>' + T('Reason') + '</b> <q><bdi>' + esc(o.quote) + '</bdi></q></p>' : '') + (o.intro ? '<p>' + o.intro + '</p>' : '')
    + (list.length ? '<ul>' + list.map((x) => '<li>' + say(x) + '</li>').join('') + '</ul>' : '') + (m[2] || o.tail ? '<p>' + (m[2] ? say(m[2]) : '') + (m[2] && o.tail ? ' ' : '') + (o.tail || '') + '</p>' : '') + '</div></div>';
}
const metaLine = (target, tail) => '<small class="ml">' + (target ? '<bdi>' + target + '</bdi>' : '') + '<span>' + (target ? ' · ' : '') + tail + '</span></small>';
function actBar(row) {
  return '<button type="button" class="act" data-go="resume"><span class="act-i">' + I.clock + '</span><div><b>' + T('Task in progress') + '</b><small>' + labelOf(row, { name: (k) => NET_NAME[k] || k }) + (row.target ? ' · <bdi>' + row.target + '</bdi>' : '') + ' · ' + TF('started {ago}', { ago: DT.ago(row.when) }) + '</small></div><span class="btn-w sm">' + T('Continue') + '</span></button>';
}
const FLOW = {
  follow: ['Open the profile and follow it', '', 'Shows that you follow the account', 'It does not show that you follow the account.'],
  subscribe: ['Open the channel and subscribe', '', 'Shows that you are subscribed', 'It does not show that you are subscribed.'],
  join: ['Open the channel and join it', '', 'Shows that you are a member', 'It does not show that you are a member.'],
  like: ['Open the post and like it', '', 'Shows the post with your like', 'It does not show the post with your like.'],
  comment_custom: ['Open the post and paste the comment', '', 'Shows your published comment', 'It does not show your published comment.'],
  share: ['Open the post and share it', 'Tap the Share button under the post, then choose «Send to», «Add to story» or «Copy link».', 'Shows the share menu or the confirmation', 'It does not show the share menu or the confirmation.'],
  retweet: ['Open the post and repost it', 'Tap the repost button under the post and choose «Repost».', 'Shows that the repost is done', 'It does not show that the repost is done.'],
  react: ['Open the post and add this reaction', 'Tap the reaction on the post. Do not post it as a comment.', 'Shows the post with your reaction', 'It does not show the post with your reaction.'],
  vote: ['Open the poll and choose this option', 'Tap the option with this number in the poll.', 'Shows your vote', 'It does not show your vote.'],
  comment: ['Open the post and paste the comment', '', 'Shows your published comment', 'It does not show your published comment.'],
  view: ['Open the video or the post', 'Watch the video to the end, or read the post to the end.', 'Shows the video or the post you opened', 'It does not show the video or the post you opened.'],
  favorite: ['Open the track and add it to favorites', 'Tap the heart or «Favorite» on the track.', 'Shows the track added to your favorites', 'It does not show the track added to your favorites.'],
  repost: ['Open the track and repost it', 'Tap «Repost» on the track.', 'Shows the track with your repost', 'It does not show the track with your repost.'],
  play: ['Open the track and play it', 'Listen to it for at least 30 seconds.', 'Shows the track playing', 'It does not show the track playing.'],
  shazam: ['Open the track and Shazam it', 'Play the track and let the Shazam app on your phone recognize it.', 'Shows the track recognized in Shazam', 'It does not show the track recognized in Shazam.'],
  save: ['Open the post and save it', 'Tap the bookmark under the post.', 'Shows the post saved', 'It does not show the post saved.'],
  'audius:like': ['Open the track and add it to favorites', 'Tap the heart or «Favorite» on the track.', 'Shows the track added to your favorites', 'It does not show the track added to your favorites.'],
  'bandcamp:favorite': ['Open the album or the track and add it to your wishlist', 'Tap the heart «Wishlist» on its page.', 'Shows the album or the track in your wishlist', 'It does not show the album or the track in your wishlist.'],
  'niconico:favorite': ['Open the video and add it to a mylist', 'Tap «Mylist» (マイリスト) under the video and choose a list.', 'Shows the video added to your mylist', 'It does not show the video added to your mylist.'],
  'bilibili:favorite': ['Open the video and add it to favorites', 'Tap the star (收藏) under the video and choose a folder.', 'Shows the star under the video filled', 'It does not show the star under the video filled.'],
  'coub:repost': ['Open the coub and repost it to your channel', 'Tap «Repost» under the coub and choose your channel in «My channels».', 'Shows the coub reposted to your channel', 'It does not show the coub reposted to your channel.'],
  'pinterest:save': ['Open the pin and save it to one of your boards', 'Tap «Save» on the pin and choose a board.', 'Shows the pin saved on your board', 'It does not show the pin saved on your board.'],
  'bluesky:repost': ['Open the post and repost it to your profile', 'Tap the repost button (two arrows) under the post and choose «Repost».', 'Shows the post with your repost', 'It does not show the post with your repost.'],
  'bluesky:comment': ['Open the post and post the reply', 'Tap «Reply» under the post, paste the text you got and post it.', 'Shows your reply under the post', 'It does not show your reply under the post.'],
  'reddit:comment': ['Open the post and post the comment', 'Paste the text you got as a comment on the post. If the community does not let your account comment (karma, the age of the account, its rules), cancel the task.', 'Shows your comment under the post', 'It does not show your comment under the post.'],
  'dzen:share': ['Open the article or the video and share it', 'Tap «Поделиться» (Share) under the article or the video and choose a messenger, a social network or «Копировать ссылку» (Copy link).', 'Shows the share menu open or the confirmation that the link is copied', 'It does not show the share menu or the confirmation that the link is copied.'],
  comment_like: ['Open the link and like the comment it shows', 'The comment opens at the top of the post, highlighted. Tap «Like» under that comment, not under the post.', 'Shows the comment with your like', 'It does not show the comment with your like.'],
};
const flowOf = (row) => FLOW[row.net + ':' + row.action] || FLOW[row.action] || FLOW.follow;
const SHOT_RULES = ['Your username is visible', 'Full screen, not cropped or edited'];
const PER = 10;
const hash = (s) => { let h = 2166136261; for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 16777619); h ^= h >>> 16; h = Math.imul(h, 0x85ebca6b); h ^= h >>> 13; h = Math.imul(h, 0xc2b2ae35); h ^= h >>> 16; return (h >>> 0) / 4294967296; };
const r4 = (v) => Math.round(v * 1e4) / 1e4;
function pagerOf(p) {
  if (p.total <= PER && p.pages <= 1) return '';
  const from = (p.page - 1) * PER + 1, to = from + p.rows - 1;
  const range = '<b>' + n(from) + (to > from ? '–' + n(to) : '') + '</b>';
  return '<div class="pager"><span class="pg-t">' + (p.exact === false ? range : TF('{range} of {total}', { range, total: n(p.total) })) + '</span>'
    + '<button class="pg-b" data-page="' + (p.page - 1) + '" aria-label="' + T('Previous page') + '"' + (p.page <= 1 ? ' disabled' : '') + '>' + I.back + '</button>'
    + '<button class="pg-b" data-page="' + (p.page + 1) + '" aria-label="' + T('Next page') + '"' + (p.page >= p.pages ? ' disabled' : '') + '>' + I.chev + '</button></div>';
}
const LINK4 = { audius: ['audius.co/{h}', 'audius.co/{h}/night-drive'], bandcamp: ['citynotes.bandcamp.com', 'citynotes.bandcamp.com/album/night-drive'],
  rumble: ['rumble.com/c/{h}', 'rumble.com/v6xk2q4-night-drive.html'], bilibili: ['space.bilibili.com/3546512345', 'www.bilibili.com/video/BV1GJ411x7h7'],
  niconico: ['www.nicovideo.jp/user/12345678', 'www.nicovideo.jp/watch/sm9'], clapper: ['www.clapperapp.com/{h}', 'www.clapperapp.com/video/0rn1pJ10E1kvPeYy'],
  artstation: ['www.artstation.com/{h}', 'www.artstation.com/artwork/4LOQ8'], coub: ['coub.com/{h}', 'coub.com/view/4aoiqg'],
  reddit: ['www.reddit.com/user/{h}', 'www.reddit.com/r/AskReddit/comments/1g6x5qk/'], bluesky: ['bsky.app/profile/{h}.bsky.social', 'bsky.app/profile/{h}.bsky.social/post/3l6oveex3ii2l'],
  pinterest: ['www.pinterest.com/{h}', 'www.pinterest.com/pin/1407443629147392/'] };
function linkOf(net, row) {
  if (row.url) return row.url;
  if (row.target && !isHandle(row.target)) return row.target;
  const h = (row.target || '@citynotes').slice(1);
  if (row.action === 'comment_like') return 'www.linkedin.com/feed/update/urn:li:activity:7254101934829056000?commentUrn=urn%3Ali%3Acomment%3A%28activity%3A7254101934829056000%2C7254107763425198080%29';
  if (LINK4[net]) return LINK4[net][['follow', 'subscribe', 'join'].includes(row.action) ? 0 : 1].replace('{h}', h);
  if (['follow', 'subscribe', 'join'].includes(row.action)) return ({ instagram: 'instagram.com/', youtube: 'youtube.com/@', tiktok: 'tiktok.com/@', twitter: 'x.com/', linkedin: 'linkedin.com/company/', telegram: 't.me/', threads: 'threads.net/@', facebook: 'facebook.com/' }[net] || net + '.com/') + h;
  return ({ instagram: 'instagram.com/p/C9kQ2xLr7aM', youtube: 'youtube.com/watch?v=v_iWa0mGSq0', tiktok: 'tiktok.com/@' + h + '/video/7412203318', twitter: 'x.com/' + h.replace(/\./g, '_') + '/status/18402277', linkedin: 'linkedin.com/posts/' + h + '_7204', telegram: 't.me/' + h + '/418', threads: 'threads.net/@' + h + '/post/C9kQ2x', facebook: 'facebook.com/' + h + '/posts/7204' }[net]) || net + '.com/post/418';
}
const AX = {};
const AX_SAY = {
  title: ['{net} accounts', 'Tasks start from the chosen account', 'no such list: the default account is set in the profile only, by a star next to an account (POST /profile/socials/:id/set-default · toast “Default account updated”)'],
  ask: ['Which {net} account do you use now?', 'Tasks will start from it. You can switch at any time.', '409 PICK_ACCOUNT_REQUIRED at every start while no default is set · window “Choose account — Select which {platform} account to use for this task”; the choice is not remembered'],
  switched: ['{net} tasks now start from {acc}', '', 'nothing: the account cannot be changed from the Tasks page'],
  open0: ['No tasks right now', '', 'the picker shows how many tasks the account has done, not how many are open for it'],
  add: ['Link another account', '{n} of {total} linked', 'only in the profile'],
  full: ['{lim} of {lim} linked. To link another account, unlink one in your profile.', '', '400 MAX_SLOTS · “Maximum {limit} {platform} account(s) allowed (you have {used})”, said after the name is typed in the profile'],
  manage: ['Manage accounts', '', ''],
  stays: ['Your task in progress stays with {acc}.', '', 'the task in progress keeps the account it was started with (task_completions.social_account_id); nothing says so'],
  dry: ['No tasks for {acc} right now', 'Your other {net} account has tasks.', 'the list of the network is simply empty'],
  dryMany: ['No tasks for {acc} right now', 'Your other {net} accounts have tasks:', 'the list of the network is simply empty'],
  dryGo: ['Switch to {acc}', '', ''],
  hint: ['{acc} has {n} {net} tasks', 'Switch', 'nothing'],
  gone: ['{was} is no longer linked', '{net} tasks now start from {now}.', 'the default pointer is cleared without a word; tasks go to the account linked last, or the picker comes back at every task'],
  goneWarn: ['{was} was unlinked after a warning', '{net} tasks now start from {now}.', 'notification “Warning issued — social account unlinked”; the Tasks page says nothing'],
  goneAsk: ['{was} is no longer linked', 'Choose the {net} account you use now.', 'the picker comes back at every task'],
  goneLast: ['{was} is no longer linked', 'Link an account to open {net} tasks.', 'the network shows as not linked'],
  stale: ['{acc} can no longer be used', 'It was unlinked or is being checked again. {net} tasks start from {now}.', 'when a task is started: 400 INVALID_ACCOUNT · toast “Provided account is not approved or not yours”; when the default is set in the profile: 404 “Account not found” · 400 “Account not approved yet”'],
  hourly: ['Your accounts share this limit.', '', 'the hourly limit is counted per person for a network and a kind of task (task_completions.user_id); nothing says so'],
  accounts: ['Accounts', '', ''],
  seeWarn: ['See the warning', '', ''],
  choose: ['Choose', '', ''],
  link: ['Link account', '', ''],
  taskCell: ['Account', '', 'the task window does not show the account'],
  inApp: ['Do it from {acc}: check which account is open in {net}.', '', 'nothing: a task done from the other account of the person is rejected by the check'],
  taskBack: ['Back to the task', '', ''],
  move: ['Do this task from another account?', 'It starts again from the account you choose, and its time starts over.', 'only by hand: cancel the task (POST /tasks/:id/cancel), then start it again and pick the other account'],
  moveCmt: ['You get a new comment text.', '', 'a cancelled comment goes back to the pool; a new start takes another one'],
  moveNow: ['Doing this task now', '', ''],
  moveWas: ['Already did this task', '', ''],
  moveKeep: ['Keep {acc}', '', ''],
  moving: ['Changing the account…', '', ''],
  moved: ['The task now runs from {acc}', '', ''],
  moveNet: ['The account was not changed', 'The task stays with {acc}. Check your connection and try again.', 'toast “Network error”'],
  moveServer: ['The account was not changed', 'Something went wrong on our side. The task stays with {acc}. Please try again in a minute.', '500 · toast “Server error”'],
  moveDone: ['{acc2} already did this task', 'The task stays with {acc}.', '400 ALREADY_CLAIMED · toast “You already claimed this task” — after the task with the first account was already cancelled'],
};
const AX_SHUT = {
  draft: ['Finish linking your {net} account', 'The code is waiting to be added to your profile. Its tasks open after the check.', 'Continue'],
  review: ['Your {net} account is on review', 'Its tasks open as soon as it is accepted. You get a notification.', 'See the account'],
  rejected: ['Your {net} account was not accepted', 'See why, then link it again or link another one.', 'See why'],
  dead: ['{net} does not show your account', 'It was renamed, closed or deleted. Check it again, or link another one.', 'See the account'],
  susp: ['Your account is suspended by {net}', 'When you get it back, check it again and it works as before. Or link another one.', 'See the account'],
};
const AX_ST = { draft: ['Not finished', 'warn'], review: ['On review', 'warn'], rejected: ['Not accepted', 'bad'], dead: ['Not found', 'bad'], susp: ['Suspended', 'bad'] };
const AX_RANK = { ok: 0, draft: 1, review: 2, rejected: 3, dead: 4, susp: 4 };
const axT = TF;
const axS = (key, i, v) => axT(AX_SAY[key][i || 0], v);
const axName = (net, name) => '<bdi>' + accAt(net) + esc(name) + '</bdi>';
const axNet = (net, w) => (w && w.name ? w.name(net) : (NETS.find((x) => x[0] === net) || [net, net[0].toUpperCase() + net.slice(1)])[1]);
const axPlain = (net, name) => accAt(net) + name;
const axId = (net, name) => { const x = accsIn(net).find((y) => y[1] === name); return (x && x[5] && x[5].id) || null; };
const axKeep = (net, name) => { const id = axId(net, name); if (id) HOST.act('acc-use', { id }); };
const AX_WIN = { 'acc-task-list': { task: 'accs' }, 'acc-task-move': { task: 'move' }, 'acc-task-moving': { task: 'move' } };
let axTaskScene = (s) => AX_WIN[s] || null;
function axClosed() {
  const out = [], seen = {};
  myAccts().forEach((a) => { const s = seen[a[0]] = seen[a[0]] || { any: 0, ok: 0 }; s.any++; if (a[2] === 'ok') s.ok++; });
  Object.keys(seen).forEach((k) => { if (!seen[k].ok) out.push(k); });
  if (STATE.axn && STATE.axn.k === 'goneLast' && !out.includes(STATE.axn.net)) out.push(STATE.axn.net);
  return out;
}
const axSorted = (net) => accsIn(net).map((a, i) => [a, i]).sort((x, y) => AX_RANK[x[0][2]] - AX_RANK[y[0][2]] || x[1] - y[1]).map((x) => x[0]);
const axMulti = (net) => accsIn(net).length > 1;
const axUsed = (net) => accsIn(net).filter((a) => a[2] !== 'rejected' && a[2] !== 'review').length;
function axAv(net, name, cls) {
  const parts = name.split(/[._\-\s]+/).filter(Boolean), two = ((parts[0] || name)[0] + (parts[1] ? parts[1][0] : (parts[0] || name)[1] || '')).toUpperCase();
  const taken = []; let k = 0;
  for (const a of accsIn(net)) { k = nameNum(a[1]) % AV.length; while (taken.includes(k)) k = (k + 1) % AV.length; taken.push(k); if (a[1] === name) break; }
  if (!accsIn(net).some((a) => a[1] === name)) k = nameNum(name) % AV.length;
  return '<span class="pav ' + cls + '" style="--a:' + AV[k][0] + ';--b:' + AV[k][1] + '" aria-hidden="true">' + esc(two) + '</span>';
}
const axTasks = (v) => (v ? '<span class="n">' + n(v) + '</span>' + gap() + pl(v, 'task', 'tasks') : T(AX_SAY.open0[0]));
const axProfile = (net, name) => href('profile', 'do=acc&net=' + net + '&name=' + encodeURIComponent(name));
function axRow(net, a, how, mark, o) {
  const name = a[1], st = a[2], on = mark === name, av = axAv(net, name, 'ax-a');
  if (st !== 'ok') return '<a class="ax-row off" href="' + axProfile(net, name) + '">' + av + '<span class="ax-m"><b>' + axName(net, name) + '</b><small class="' + AX_ST[st][1] + '">' + T(AX_ST[st][0]) + '</small></span>' + I.chev + '</a>';
  const off = !!(o.off && name in o.off), busy = o.busy === name, sub = off ? o.off[name] : o.open ? axTasks(o.open(a)) : '';
  return '<button class="ax-row' + (on ? ' on' : '') + (busy ? ' busy' : '') + '" role="radio" aria-checked="' + on + '" data-go="' + how + '" data-ax="' + esc(name) + '" data-axn="' + net + '"' + (off || o.busy ? ' disabled' : '') + '>'
    + av + '<span class="ax-m"><b>' + axName(net, name) + '</b>' + (sub ? '<small>' + sub + '</small>' : '') + '</span><i class="ax-ok">' + (busy ? '<span class="ax-spin"></span>' : on ? I.check : '') + '</i></button>';
}
function axRows(net, list, how, mark, o) {
  const ok = list.filter((a) => a[2] === 'ok'), rest = list.filter((a) => a[2] !== 'ok');
  return '<div class="ax-list' + (o.box ? ' box' : '') + '"><div class="ax-grp" role="radiogroup" aria-label="' + esc(axS('title', 0, { net: axNet(net, o.w) })) + '">' + ok.map((a) => axRow(net, a, how, mark, o)).join('') + '</div>' + rest.map((a) => axRow(net, a, how, mark, o)).join('') + '</div>';
}
function axMore(net) {
  const k = axUsed(net), lim = accLimit(net);
  if (lim < 2) return '';
  return k < lim ? '<a class="ax-row add" href="' + href('profile', 'do=add&net=' + net) + '"><span class="ax-plus">' + I.plus + '</span><span class="ax-m"><b>' + axS('add') + '</b><small>' + axS('add', 1, { n: k, total: lim }) + '</small></span>' + I.chev + '</a>'
    : '<p class="ax-lim">' + axS('full', 0, { lim }) + '</p>';
}
function axPill(net, w) {
  const cur = accCur(net), open = !!(STATE.ax && STATE.ax.net === net), nm = axNet(net, w);
  return '<button class="ax end" data-go="ax-open" data-axn="' + net + '" aria-haspopup="dialog" aria-expanded="' + open + '" aria-label="' + esc(TF('{name}: {value}', { name: nm, value: cur ? TF('{a}. {b}', { a: axPlain(net, cur[1]), b: T('Switch account') }) : T('Switch account') })) + '" data-coach="acc">'
    + (cur ? axAv(net, cur[1], 'ax-a') + axName(net, cur[1]) : '<b>' + T('Choose account') + '</b>') + I.down + '</button>';
}
function axBody(net, w) {
  const cur = accCur(net), t = STATE.tacc, run = t && (t.net === net || t.id === '*') ? t.name : '';
  return axRows(net, axSorted(net), 'ax-use', cur ? cur[1] : '', { w, open: (a) => w.openFor(net, a) })
    + (run ? '<p class="ax-say">' + I.clock + '<span>' + axS('stays', 0, { acc: axName(net, run) }) + '</span></p>' : '')
    + axMore(net) + '<div class="ax-foot"><a class="tlink" href="' + href('profile', 'do=accounts') + '">' + axS('manage') + '</a></div>';
}
const axHead = (net, w, x) => '<div class="tk-h">' + (x ? plate(net, 'md') : '') + '<div><h2 id="ax-title">' + axS('title', 0, { net: axNet(net, w) }) + '</h2><p>' + axS('title', 1) + '</p></div>' + (x ? '<button class="xbtn" data-go="ax-close" aria-label="' + T('Close') + '">' + I.x + '</button>' : '') + '</div>';
const axPop = (net, w) => (STATE.ax && STATE.ax.net === net ? '<div class="ax-pop" role="dialog" aria-labelledby="ax-title" tabindex="-1" data-ax-box="1">' + axHead(net, w, false) + axBody(net, w) + '</div>' : '');
const axSheet = (w) => (STATE.ax ? '<div class="ov" data-go="ax-close" data-ax-ov="1"><div class="ov-box ax-box" role="dialog" aria-modal="true" aria-labelledby="ax-title" tabindex="-1" data-ax-box="1"><div class="grab"></div>' + axHead(STATE.ax.net, w, true) + axBody(STATE.ax.net, w) + '</div></div>' : '');
const axAsk = (net, w) => '<div class="ax-ask"><div class="tk-q"><b>' + axS('ask', 0, { net: axNet(net, w) }) + '</b><span>' + axS('ask', 1) + '</span></div>'
  + axRows(net, accsOk(net), 'ax-use', '', { w, box: 1, open: (a) => w.openFor(net, a) }) + '</div>';
const axOthers = (net, w) => { const cur = accCur(net); return accsOk(net).filter((a) => a !== cur && (!cur || a[1] !== cur[1]) && w.openFor(net, a) > 0); };
function axDry(net, w, others) {
  const cur = accCur(net), nm = axNet(net, w), one = others.length === 1;
  return '<div class="empty ax-dry">' + plate(net, '') + '<h3>' + axS('dry', 0, { acc: axName(net, cur[1]) }) + '</h3><p>' + axS(one ? 'dry' : 'dryMany', 1, { net: nm }) + '</p>'
    + (one ? '<div class="row"><button class="btn-p" data-go="ax-use" data-ax="' + esc(others[0][1]) + '" data-axn="' + net + '">' + axS('dryGo', 0, { acc: axName(net, others[0][1]) }) + ' ' + I.arrow + '</button></div><p class="ax-sub">' + axTasks(w.openFor(net, others[0])) + '</p>'
      : axRows(net, others, 'ax-use', '', { w, box: 1, open: (a) => w.openFor(net, a) })) + '</div>';
}
function axShut(net, w) {
  const a = axSorted(net)[0]; if (!a || !AX_SHUT[a[2]]) return '';
  const m = AX_SHUT[a[2]], nm = axNet(net, w);
  return '<div class="empty">' + plate(net, '', 1) + '<h3>' + axT(m[0], { net: nm }) + '</h3><p>' + TF('{a}. {b}', { a: axName(net, a[1]) + ' · ' + T(AX_ST[a[2]][0]), b: axT(m[1], { net: nm }) }) + '</p>'
    + '<div class="row"><a class="btn-p" href="' + axProfile(net, a[1]) + '">' + T(m[2]) + ' ' + I.arrow + '</a></div></div>';
}
function axNotes(net, w) {
  let h = '';
  const x = STATE.axn;
  if (x && (!net || net === x.net) && !(x.k === 'goneLast' && net)) {
    const v = { was: axName(x.net, x.was), acc: axName(x.net, x.was), now: x.now ? axName(x.net, x.now) : '', net: axNet(x.net, w) }, warn = x.k === 'goneWarn' || x.k === 'stale';
    const act = x.k === 'goneWarn' ? '<a class="btn" href="' + href('profile', 'scene=warn1') + '">' + axS('seeWarn') + '</a>'
      : x.k === 'goneLast' ? '<a class="btn" href="' + href('profile', 'do=add&net=' + x.net) + '">' + axS('link') + '</a>'
        : x.k === 'goneAsk' ? (net ? '' : '<button class="btn" data-net="' + x.net + '">' + axS('choose') + '</button>')
          : axMulti(x.net) ? '<button class="btn" data-go="ax-open" data-axn="' + x.net + '" data-ax-far="1">' + axS('accounts') + '</button>' : '';
    h += '<div class="note ' + (warn ? 'warn ' : '') + 'ax-note" role="status">' + (warn ? I.warn : I.info) + '<div><b>' + axS(x.k, 0, v) + '</b><p>' + axS(x.k, 1, v) + '</p>' + act + '</div></div>';
  }
  if (!net) w.linked.forEach((l) => { const k = l[0]; if (accLimit(k) < 2 || l[2] > 0 || !accCur(k)) return;  const o = axOthers(k, w).sort((a, b) => w.openFor(k, b) - w.openFor(k, a))[0]; if (!o) return;
    h += '<div class="strip ax-hint">' + plate(k, 'xs') + '<span><b>' + axS('hint', 0, { acc: axName(k, o[1]), n: '<span class="n">' + n(w.openFor(k, o)) + '</span>', net: axNet(k, w) }) + '</b></span><button class="lnk" data-go="ax-use" data-ax="' + esc(o[1]) + '" data-axn="' + k + '">' + axS('hint', 1) + ' ' + I.chev + '</button></div>'; });
  return h ? '<div class="feed-notes">' + h + '</div>' : '';
}
let histAcc = (r) => r.acc || '';
function taskAcc(row) {
  const t = STATE.tacc;
  if (t && (t.id === row.id || t.id === '*')) return t.name;
  return row.acc || (accCur(row.net) || [])[1] || '';
}
function axCell(row, o, can) {
  const name = taskAcc(row), none = !name && accsOk(row.net).length > 1; can = can && accsOk(row.net).length > 1;
  const val = none ? '<b class="ax-pick">' + axS('choose') + '</b>' : '<b>' + axName(row.net, name || ME().name) + '</b>';
  return can || none ? '<button class="sum-b' + (none ? ' ask' : '') + '" data-go="ax-task" aria-label="' + esc(TF('{name}: {value}', { name: axS('taskCell'), value: name ? TF('{a}. {b}', { a: axPlain(row.net, name), b: T('Switch account') }) : T('Switch account') })) + '"><span>' + axS('taskCell') + '</span><i>' + val + I.down + '</i></button>'
    : '<div><span>' + axS('taskCell') + '</span>' + val + '</div>';
}
function axTaskBody(kind, row, w, o) {
  const net = row.net, nm = axNet(net, w), cur = accCur(net), now = taskAcc(row), open = w.openFor ? (a) => w.openFor(net, a) : null, m = STATE.axm || {};
  if (kind === 'pick') return ['<div class="tk-b"><div class="tk-q"><b>' + axS('ask', 0, { net: nm }) + '</b><span>' + axS('ask', 1) + '</span></div>' + axRows(net, accsOk(net), 'ax-pick', '', { w, box: 1, open }) + '</div>',
    '<div class="tk-f2"><button class="btn" data-go="new">' + T('Cancel') + '</button></div>'];
  if (kind === 'accs') return ['<div class="tk-b"><div class="tk-q"><b>' + axS(cur ? 'title' : 'ask', 0, { net: nm }) + '</b><span>' + axS(cur ? 'title' : 'ask', 1) + '</span></div>' + axRows(net, axSorted(net), 'ax-take', cur ? cur[1] : '', { w, box: 1, open }) + '</div>',
    '<div class="tk-f2"><button class="btn" data-go="new">' + axS('taskBack') + '</button></div>'];
  const cmt = isCmt(row.action), fail = m.fail ? AX_SAY[m.fail] : null, v = { acc: axName(net, now), acc2: m.who ? axName(net, m.who) : '' };
  return ['<div class="tk-b"><div class="tk-q"><b>' + axS('move') + '</b><span>' + axS('move', 1) + (cmt ? ' ' + axS('moveCmt') : '') + '</span></div>'
    + axRows(net, accsOk(net), 'ax-move', now, { w, box: 1, busy: m.busy, off: Object.assign({ [now]: axS('moveNow') }, m.fail === 'moveDone' ? { [m.who]: axS('moveWas') } : null) })
    + (m.busy ? '<p class="ax-sr" role="status">' + axS('moving') + '</p>' : '') + '</div>',
  (fail ? '<div class="note ' + (m.fail === 'moveDone' ? 'warn' : 'bad') + '" role="alert">' + I.warn + '<div><b>' + axT(fail[0], v) + '</b><p>' + axT(fail[1], v) + '</p></div></div>' : '')
    + '<div class="tk-f2"><button class="btn" data-go="ax-keep"' + (m.busy ? ' disabled' : '') + '>' + axS('moveKeep', 0, { acc: axName(net, now) }) + '</button></div>'];
}
function axGo(go, c, el, row) {
  if (!/^ax-/.test(go)) return false;
  const net = row ? row.net : '', name = el && el.dataset.ax, at = tsc(c.scene());
  const use = () => { if (c.keep) c.keep(); STATE.cur = Object.assign({}, STATE.cur, { [net]: name }); STATE.axn = null; axKeep(net, name); };
  const back = () => (at.task === 'move' ? AX.ret || 'task-run' : 'task-new');
  if (go === 'ax-task') { STATE.axm = null; if (c.keep) c.keep(); if (c.pin) c.pin(); const run = STARTED.includes(at.task); AX.ret = run ? c.scene() : ''; AX.list = true; c.set(run ? 'acc-task-move' : 'acc-task-list'); }
  else if (go === 'ax-keep') { STATE.axm = null; AX.cell = true; c.set(back()); }
  else if (go === 'ax-take') { const same = (accCur(net) || [])[1] === name; use(); AX.cell = true; c.set('task-new'); if (!same) toast(axPlainSay('switched', net, name)); }
  else if (go === 'ax-pick') { use(); taskStart(c, row); }
  else if (go === 'ax-move') { STATE.axm = { busy: name }; c.set('acc-task-moving');
    HOST.act('task-move', { order: row.order, account: axId(net, name), name }).then((r) => {
      if (!STATE.axm || STATE.axm.busy !== name) return;
      if (!r.ok) { STATE.axm = { fail: r.code === 'ALREADY_CLAIMED' ? 'moveDone' : r.code === 'OFFLINE' || r.code === 'TIMEOUT' ? 'moveNet' : 'moveServer', who: name }; c.set('acc-task-move'); return; }
      STATE.axm = null; use(); STATE.tacc = { id: row.id, net, name }; STATE.done = {}; AX.cell = true; if (c.moved) c.moved(r.data || {}); c.set(tsc(AX.ret || '').apiMode ? 'task-api' : 'task-run'); toast(axPlainSay('moved', net, name)); }); }
  else return false;
  return true;
}
const axPlainSay = (key, net, name) => given(T(AX_SAY[key][0]).replace('{net}', axNet(net)).replace('{acc}', axPlain(net, name)));
function axUse(net, name) {
  const was = accCur(net);
  STATE.ax = null; AX.back = true;
  if (was && was[1] === name) { render(); return; }
  const run = STARTED.includes(tsc(STATE.scene || '').task);
  if (run && !STATE.tkeep && PAGE.view) { const v = PAGE.view(ME()); if (v.row) STATE.tkeep = v.row; }
  if (!run) { STATE.tkeep = null; STATE.sel = ''; if (STATE.scene !== 'feed-active') STATE.scene = 'feed'; }
  STATE.cur = Object.assign({}, STATE.cur, { [net]: name }); STATE.axn = null; STATE.page = 1; STATE.net = net; axKeep(net, name);
  STATE.axl = true; render(); toast(axPlainSay('switched', net, name));
  clearTimeout(AX.t); AX.t = setTimeout(() => { STATE.axl = false; render(); }, 320);
}
function axClick(e) {
  const g = e.target.closest('[data-go^="ax-"]');
  if (STATE.ax) {
    const inside = e.target.closest('[data-ax-box]');
    if (!inside && !(g && g.dataset.go === 'ax-open')) { e.preventDefault(); STATE.ax = null; AX.back = true; render(); return true; }
  }
  if (!g || ['ax-task', 'ax-take', 'ax-pick', 'ax-move', 'ax-keep'].includes(g.dataset.go)) return false;
  e.preventDefault(); if (g.disabled) return true;
  const go = g.dataset.go, net = g.dataset.axn || (STATE.ax && STATE.ax.net) || '';
  if (go === 'ax-open') { AX.far = !!g.dataset.axFar; STATE.ax = STATE.ax ? null : { net }; if (!STATE.ax) AX.back = true; else AX.focus = true;
    if (/^feed-(nets|types|sort)$/.test(STATE.scene)) STATE.scene = 'feed'; render(); }
  else if (go === 'ax-close') { STATE.ax = null; AX.back = true; render(); }
  else if (go === 'ax-use') axUse(net, g.dataset.ax);
  return true;
}
function axKeys(e) {
  const box = document.querySelector('[data-ax-box]');
  const group = e.target.closest && e.target.closest('.ax-list');
  if (group && ['ArrowUp', 'ArrowDown', 'Home', 'End'].includes(e.key)) {
    const all = [...group.querySelectorAll('.ax-row:not([disabled])')], i = all.indexOf(e.target.closest('.ax-row'));
    const to = e.key === 'Home' ? 0 : e.key === 'End' ? all.length - 1 : i + (e.key === 'ArrowUp' ? -1 : 1);
    if (all[to]) all[to].focus(); e.preventDefault(); return true;
  }
  if (!STATE.ax || !box) return false;
  if (e.key === 'Escape') { STATE.ax = null; AX.back = true; render(); e.preventDefault(); return true; }
  if (e.key === 'Tab') {
    const f = [...box.querySelectorAll('button:not([disabled]), a[href]')].filter((el) => el.offsetParent !== null);
    if (!f.length) return false;
    const i = f.indexOf(document.activeElement);
    f[i < 0 ? (e.shiftKey ? f.length - 1 : 0) : (i + (e.shiftKey ? f.length - 1 : 1)) % f.length].focus(); e.preventDefault(); return true;
  }
  return false;
}
function axAfter() {
  const box = document.querySelector('[data-ax-box]');
  if (box && AX.focus) { AX.focus = false; const el = box.querySelector('.ax-row.on') || box.querySelector('.ax-row') || box; el.focus({ preventScroll: true }); }
  if (!box && AX.back) { AX.back = false; const el = document.querySelector('.ax[data-go="ax-open"]'); if (el && !AX.far) el.focus({ preventScroll: true }); AX.far = false; }
  if (AX.list) { AX.list = false; const el = document.querySelector('.tk .ax-row.on:not([disabled])') || document.querySelector('.tk .ax-row:not([disabled])'); if (el) el.focus({ preventScroll: true }); }
  if (AX.cell) { AX.cell = false; const el = document.querySelector('.tk .sum-b'); if (el) el.focus({ preventScroll: true }); }
}
PLUG.click.push(axClick);
PLUG.keys.push(axKeys);
PLUG.after.push(axAfter);
const START_ERR = {
  active: ['warn', 'You have another task in progress', 'Finish “{task}” or cancel it. Then you can start this one.', 'Open that task', 'resume', 'TASK_IN_PROGRESS · toast “You already have an active task. Complete or cancel it first.”'],
  cooldown: ['', 'A short pause between tasks', 'The button will be ready in a few seconds.', '', '', 'COOLDOWN · toast “Please wait 4s before taking a new task.”'],
  taken: ['warn', 'All places are taken', 'Someone took the last place a moment ago.', 'Next task', 'next', 'SLOTS_TAKEN · toast «все места заняты: задание уже разобрали» (in Russian for every language) · “Task is fully claimed” · DRIP_COOLDOWN “Task is currently full. Please try another one.”'],
  daily: ['warn', 'Daily limit reached', 'You have done {tasks} today. You can take tasks again in {wait}.', 'See today’s tasks', 'mytasks', 'DAILY_LIMIT · toast “Daily task limit reached (2000). Come back tomorrow!”'],
  hourly: ['warn', 'Hourly limit reached', 'You have done {limit} {kind} on {net} this hour. They open again in about {wait}. Other kinds of tasks are available.', 'Show other tasks', 'feed', 'HOURLY_LIMIT · window with ⏱ “Hourly limit reached — You\'ve completed {limit} {platform} {action} tasks this hour. Try again in ~{minutes} min, or pick a different platform.” (platform and action as codes: “twitter retweet”)'],
  kindday: ['warn', 'Daily limit reached', '', 'Show other tasks', 'feed', 'KIND_DAILY_LIMIT · 429 (12.11.2026): the limit of a day of one kind (src/lib/task-limits.js) — the feed hides the kind until the site’s midnight (UTC); a list drawn before the limit was reached still offers it. The text is the sentence of the strip above the list («{kind} on {net} are paused for about {wait}.»)'],
  noaccount: ['warn', 'No {net} account is linked', 'This task is done from your own {net} account. Link one in your profile to take it.', 'Link account', 'profile', 'NO_SOCIAL_ACCOUNT · toast “You need an approved twitter account to complete this task. Go to Profile → Social Accounts to link one.”'],
  notmain: ['warn', '{net} tasks go to {acc}', 'One account per network: {acc} is your main {net} account. Refresh the page to take tasks from it.', 'Refresh the page', 'reload', 'NOT_MAIN_ACCOUNT · 409 “One account per network: tasks go to your main account @…” (services/one-account.js): the page was drawn before the rule began, or another account was made the main one meanwhile'],
  badaccount: ['bad', '{acc} can no longer be used', 'It was unlinked or is being checked again. Choose another account for this task.', 'Choose account', 'pick', 'INVALID_ACCOUNT · toast “Provided account is not approved or not yours”'],
  attempts: ['bad', 'No attempts left', 'This task was rejected {times}, so it is closed for you.', 'Next task', 'next', 'MAX_ATTEMPTS · toast “Maximum attempts reached (5). This task is no longer available to you.”'],
  nocomments: ['warn', 'No comment texts left', 'Every comment for this task is already taken.', 'Next task', 'next', 'no code · toast “No comments available for this task”'],
  own: ['', 'This is your own order', 'You cannot earn on a task that you ordered.', 'Next task', 'next', 'no code · toast “Cannot complete your own order”'],
  notfound: ['', 'This task is closed', 'It was finished or removed a moment ago.', 'Next task', 'next', '404 · toast “Task not found or inactive” / “Task not found”'],
  claimed: ['', 'You already took this task', 'You will find it in My tasks with its status.', 'Open My tasks', 'mytasks', 'ALREADY_CLAIMED · toast “You already claimed this task”'],
  restricted: ['warn', 'Your account is restricted', 'You cannot take tasks until the restriction is lifted.', 'What to do', 'why', '403 SUSPICIOUS · toast “account_restricted” (shown as is)'],
  netpaused: ['warn', '{net} tasks are paused until {date}: the follows sent from your account were not made.', '{net} does not show the follows made from your account. Usually this means that {net} has limited your account. Open any profile on {net} and check that your follow stays. Other networks work as usual.', 'Show other tasks', 'feed', 'NETWORK_PAUSED · 403 (01.11.2026): a warning «Follows not made» pauses its network for the person for some days (src/lib/follow-pause.js); the feed does not list its tasks, a list read a moment before may'],
  level: ['warn', 'For a higher Social Score level', 'This {net} task pays more and goes to accounts of a higher Social Score level. The {net} account you take tasks from is not on that level yet. Other tasks stay open to you.', 'Show other tasks', 'feed', 'LEVEL_REQUIRED · 403 (06.11.2026): an order of a service of a Social Score level, started from an account that is not on its level (services/trust-score.js canTake)'],
  levelc: ['warn', '{net} tasks are closed for now', 'The check rejected more than half of your {net} tasks in 30 days. {net} tasks open again once fewer than half of the tasks of 30 days are rejected. Other networks work as usual.', 'Show other tasks', 'feed', 'LEVEL_C · 403 (26.11.2026): Social Score level C for the work (services/trust-score.js closedFor), off unless the owner switched it on'],
  igprivate: ['warn', 'Your Instagram account is private', 'We cannot confirm follows from a private account. Make {acc} public in the Instagram settings and try again in a few minutes.', 'Show other tasks', 'feed', 'IG_ACCOUNT_PRIVATE · 403 (20.11.2026): Instagram follows are paid by the account’s following count (services/ig-count-check.js) and a look found the account private — it takes no Instagram follow until a look sees it open; the try itself asks for that look.'],
  iggone: ['warn', 'We cannot find your Instagram account', 'Make sure {acc} exists and is not blocked on Instagram, then try again in a few minutes.', 'Show other tasks', 'feed', 'IG_ACCOUNT_GONE · 403 (20.11.2026): the following count does not find the account on Instagram (deleted, blocked or renamed) — it takes no Instagram follow until a look finds it; the try itself asks for that look. The account stays linked: the note says what to check, not «it was unlinked»'],
  igfirst: ['', 'Your follows are being checked', 'Please wait a few minutes: we are checking the follows you have sent. Then you can go on. Other tasks are open as usual.', 'Show other tasks', 'feed', 'IG_FIRST_FOLLOWS · 403 (20.11.2026): an account the following count has not proven yet takes no new Instagram follow while its first follows wait for their look (services/ig-count-check.js startGate, igcc_probation_follows); the look comes two minutes after the last of them'],
  paused: ['', 'Tasks are paused for a short time', 'New tasks are not given out right now. The tasks you sent are checked as usual, and your balance stays as it is.', 'Open My tasks', 'mytasks', 'nothing: the switch "Tasks" of the admin panel was read by no code'],
  server: ['bad', 'Could not start the task', 'Check your connection and try again.', 'Try again', 'start', '500 toast “Server error” · “Network error”'],
};
const SUBMIT_ERR = {
  toolarge: ['bad', 'This file is too large', 'The limit is {mb} MB. Choose a smaller screenshot.', 'Choose another screenshot', 'file', 'a file over 10 MB: toast “File too large (max 5 MB)” from the page · from 5 to 10 MB: 413 “File too large. Maximum size is 10MB. Please resize your screenshot and try again.” from the server, whose real limit is 5 MB', 'file'],
  format: ['bad', 'This file type is not accepted', 'Use a JPG, PNG or WebP image.', 'Choose another screenshot', 'file', 'toast “Only JPG, PNG, WebP images are allowed” from the page · the same words from the server’s own filter reach a person as 500 “Internal server error”', 'file'],
  duplicate: ['bad', 'This screenshot was already sent', 'Every task needs its own screenshot. Take a new one for this task.', 'Choose another screenshot', 'file', 'toast “This screenshot has already been submitted. Please provide a unique screenshot.”', 'file'],
  inactive: ['warn', 'This task is no longer active', 'It was cancelled because the screenshot did not arrive in time. You can start it again.', 'Start again', 'start', 'toast “No active task to submit. Start the task first.” · the same for check, cancel and report'],
  changed: ['', 'The task has just been updated', 'Refresh to see its current status.', 'Refresh', 'review', '409 · toast “Task state changed, please refresh.” · “task_state_changed” (shown as is)'],
  verifyerr: ['bad', 'The screenshot was not sent', 'Something went wrong on our side. Your screenshot is still here, send it again.', 'Send again', 'send', '500 · toast “Verification service error, please try again.” · “Server error” · a reply that is not JSON (502/504 page) leaves “Uploading screenshot…” on screen for good'],
  network: ['bad', 'No connection', 'The screenshot was not sent. Check the internet and send it again.', 'Send again', 'send', 'toast “Network error”; there is no time limit on the upload'],
};
const REPORT_ERR = {
  off: ['', 'Reports are switched off for now', 'If the link does not work, cancel the task and take another one.', '', '', '503 · toast “Reporting is currently disabled”'],
  cannot: ['bad', 'Your account cannot send reports', 'If the link really does not work, please write to support.', '', '', '403 · toast “cannot_report” (shown as is)'],
};
const API_MSG = {
  checking: ['', '', '', [], 'busy', 1, 'the button says “Checking…”'],
  rechecking: ['', 'Still checking', 'This can take a minute or two. Please wait here: the reward is added as soon as your follow is confirmed. If you have not followed yet, do it now in the TikTok app.', [], 'wait', 1, '“Checking your follow — this can take a minute or two. Re-check with the timer below, or take other tasks. If you have not followed yet, do it now from the TikTok app.”'],
  too_fast: ['warn', 'A little too fast', 'Please wait a few seconds and check again.', [], 'wait', 1, '“Too fast — please wait a few seconds and try again.”'],
  busy: ['', 'The check is busy', 'Please try again in a moment.', [], 'wait', 1, '“Verification service is busy — please try again in a moment.” · also for a failed request'],
  not_found: ['bad', 'We could not find your follow from {acc}', 'Then check again in a minute.', ['Follow from the account {acc}.', 'Use the official TikTok app on your phone. Follows made in a browser are often not saved.', 'Turn off your VPN.', 'Your account may be shadow-banned: TikTok then removes a follow right after you make it.'], 'wait', 0, '“Our system could not find your follow from @account. 1. Make sure you are doing the task from the TikTok account… 2. Follow using the official TikTok app… 3. Try turning off your VPN. 4. Your account may be shadow-banned… Check and press “Check again” in a minute.” — there is no button with that name'],
  private: ['warn', 'Your following list is hidden', 'TikTok privacy settings hide it from us. Open the list to everyone in the TikTok settings, then check again.', [], 'again', 0, '“Your following list is hidden by TikTok privacy settings. Open your following list in TikTok settings and try again.” — and the button is removed, so there is nothing to try again with'],
  cooldown: ['warn', 'Follows from {acc} are not being saved', 'TikTok is not saving follows from this account right now. Follow tasks on TikTok open again in {wait}. Tip: follow in the TikTok app, without a VPN.', [], 'next', 0, '“Follows from @account are not being saved by TikTok right now. TikTok follow tasks will be available again in {hours} h. Tip: follow via the TikTok mobile app, without VPN.”'],
  unlinked: ['bad', '{acc} was unlinked', 'TikTok still does not save follows from this account, so it was unlinked. You can link it or another TikTok account again in your profile at any time.', [], 'link', 0, '“Follows from @account are still not saved by TikTok, so this account was unlinked. You can link this or another TikTok account again anytime in your Profile.”'],
  attempts_exhausted: ['warn', 'Could not confirm automatically', 'Please try again later.', [], 'next', 0, '“Could not confirm automatically. Please try again later.”'],
  comment_not_found: ['bad', 'We could not find your comment from {acc}', 'Then check again in a minute.', ['Post it from the linked account {acc}.', 'Make sure the comment is not deleted.', 'Use the official TikTok app, without a VPN. Otherwise TikTok may hide the comment.'], 'wait', 1, '“We could not find your comment from @account. 1. Make sure the comment was posted from your linked account… 2. Make sure the comment is not deleted. 3. Comment via the official TikTok app, without VPN… Comment and press “Check again” in a minute.”'],
  comment_rejected: ['bad', 'The comment was not found', 'We could not find your comment from {acc} after several checks, so the task was not approved.', [], 'next', 1, '“We could not find your comment from @account after several checks, so the task was not approved.”'],
};
const TASK_SHOT_MB = 5;
let TASK_TRIES = 5;
let TASK_GAP = 0, START_AT = 0;
const startPause = () => { if (TASK_GAP > 0) START_AT = DT.now() + TASK_GAP * 1000; };
let TASK_FILE = null, TASK_SAMPLE = null;
const tFile = () => STATE.file || (TASK_SAMPLE ? TASK_SAMPLE.file() : null);
const tPct = () => (STATE.sentPct != null ? STATE.sentPct : TASK_SAMPLE ? TASK_SAMPLE.pct : 0);
const tComment = (row) => row.comment || (TASK_SAMPLE ? TASK_SAMPLE.comment(row) : '');
const tUntil = (row) => row.until || (TASK_SAMPLE ? TASK_SAMPLE.until : 0);
const tOption = (row) => row.option || (TASK_SAMPLE ? TASK_SAMPLE.option : '');
const tSent = (row) => row.sent || (TASK_SAMPLE ? TASK_SAMPLE.sent : DT.now());
const noteV = (code) => { const v = STATE.tv || (TASK_SAMPLE ? TASK_SAMPLE.v(code) : null); return code === 'toolarge' ? Object.assign({ mb: TASK_SHOT_MB }, v) : v; };
const secTo = (until) => (until ? Math.max(0, Math.ceil((until - DT.now()) / 1000)) : 0);
const TICK = { dur: (s) => DT.dur(s), clock: (s) => Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'), min: (s) => String(Math.ceil(s / 60)) };
const tick = (until, say) => '<span data-until="' + until + '" data-say="' + say + '">' + TICK[say](secTo(until)) + '</span>';
setInterval(() => { let over = false; document.querySelectorAll('[data-until]').forEach((el) => { const s = secTo(Number(el.dataset.until)); el.textContent = TICK[el.dataset.say](s); if (!s) over = true; }); if (over) render(); }, 1000);
const STARTED = ['run', 'file', 'wait', 'up', 'expired'];
function tsc(s) {
  const o = { key: s, task: '', note: null, fileErr: null, api: '', apiMode: false, code: '', want: '', pre: null };
  if (s.startsWith('task-')) {
    const k = s.slice(5);
    o.want = { comment: 'comment_custom', expired: 'comment_custom', reaction: 'react', vote: 'vote' }[k] || '';
    o.apiMode = k === 'api';
    if (k === 'shot' || k === 'api' || k === 'drag') o.pre = { copy: 1, open: 1 };
    o.task = { comment: 'run', reaction: 'run', vote: 'run', api: 'run', shot: 'run', drag: 'run' }[k] || k;
  }
  else if (s.startsWith('nn-task-')) { o.task = 'new'; o.want = s.slice(8).split('-')[0]; }
  else if (s.startsWith('e-')) { o.task = 'new'; o.code = s.slice(2); o.note = START_ERR[o.code];
    if (o.code === 'active' && STATE.tv && STATE.tv.act && STATE.tv.act.premium) o.note = [o.note[0], T('You have a Premium task in progress')].concat(o.note.slice(2)); }
  else if (s.startsWith('s-')) { o.code = s.slice(2); o.task = 'file'; const m = SUBMIT_ERR[o.code]; if (m[6] === 'file') o.fileErr = m; else o.note = m; }
  else if (s.startsWith('api-')) { o.task = 'run'; o.apiMode = true; o.api = s.slice(4); o.pre = { copy: 1, open: 1 }; if (o.api.startsWith('comment')) o.want = 'comment_custom'; }
  else if (s.startsWith('r-')) { o.task = 'run'; o.code = s.slice(2); o.note = REPORT_ERR[o.code]; }
  else { const a = axTaskScene(s); if (a) { o.task = a.task; o.want = a.want || ''; } }
  return o;
}
const STEP_I = { copy: I.copy, open: I.out, shot: I.image, check: I.search };
function stepsOf(row, o) {
  const f = flowOf(row), cmt = isCmt(row.action), out = [];
  if (cmt) out.push(['copy', 'Copy the comment']);
  out.push(['open', f[0]]);
  const site = o.apiMode || ((!o.task || o.task === 'new') && !row.prem && !!SITE_KINDS[row.net + ':' + row.action]);
  out.push(site ? ['check', cmt ? 'Confirm your comment' : row.action === 'like' ? 'Confirm your like' : 'Confirm your follow'] : ['shot', 'Add a screenshot']);
  return out;
}
function taskView(u, o, w, row, sheet, opt) {
  const mine = !!(opt && opt.mine), close = (opt && opt.close) || 'feed';
  const net = row.net, name = w.name(net), f = flowOf(row), cmt = isCmt(row.action);
  let st = o.task === 'report' ? 'run' : o.task;
  if (cmt && ['run', 'file', 'wait'].includes(st) && tUntil(row) && !secTo(tUntil(row))) st = 'expired';
  const started = STARTED.includes(st), sent = ['review', 'approved', 'rejected', 'rejected-check'].includes(st);
  const fe = o.fileErr, api = API_MSG[o.api], live = started && st !== 'expired', file = tFile() || { name: '', kb: 0 }, busy = !!STATE.tbusy;
  const hasFile = ['file', 'wait', 'up'].includes(st), done = Object.assign({}, o.pre, STATE.done, hasFile ? { copy: 1, open: 1, shot: fe ? 0 : 1 } : null);
  const link = linkOf(net, row);
  const chip = { review: '<span class="chip warn">' + I.clock + T('On review') + '</span>', approved: '<span class="chip ok">' + I.check + T('Paid') + '</span>', rejected: '<span class="chip bad">' + T('Rejected') + '</span>', 'rejected-check': '<span class="chip bad">' + T('Rejected') + '</span>' }[st]
    || (st === 'expired' ? '<span class="chip bad">' + T('Time is over') + '</span>' : o.api === 'comment_rejected' ? '<span class="chip bad">' + T('Rejected') + '</span>' : started || st === 'move' ? '<span class="chip warn">' + T('In progress') + '</span>' : '');
  const head = (sheet ? '<div class="grab"></div>' : '') + '<div class="tk-h">' + plate(net, 'md') + '<div><h2>' + labelOf(row, w) + '</h2>' + (chip || row.target ? '<p>' + chip + (row.target ? '<bdi>' + row.target + '</bdi>' : '') + '</p>' : '') + '</div>'
    + (sheet ? '<button class="xbtn" data-go="' + close + '" aria-label="' + T('Close') + '">' + I.x + '</button>' : '') + '</div>';
  const timed = cmt && started && st !== 'expired';
  const canAcc = st === 'new' || (st === 'run' && (!api || api[4] === 'wait' || api[4] === 'again'));
  const sum = '<div class="sum nm' + (!timed && (mine || row.left == null) ? ' whn' : '') + '"><div><span>' + T('Reward') + '</span><b class="rw">' + money(row.reward) + '</b></div>' + axCell(row, o, canAcc)
    + (timed ? '<div><span>' + T('Time left') + '</span><b>' + tick(tUntil(row), 'clock') + '</b></div>' : mine || row.left == null ? '<div><span>' + T('Started') + '</span>' + factWhen(row.when) + '</div>' : '<div><span>' + T('Places left') + '</span><b>' + n(row.left) + '</b></div>') + '</div>';
  const foot = (main, links, top) => '<div class="tk-f">' + (top || '') + main + (links || '') + '</div>';
  const btn = (label, go, opt) => '<button class="btn-p' + (opt && opt.cls ? ' ' + opt.cls : '') + '"' + (go && !busy ? ' data-go="' + go + '"' : go ? ' data-go="' + go + '" disabled' : ' disabled') + (opt && opt.style ? ' style="' + opt.style + '"' : '') + '>' + label + '</button>';
  const other = '<a class="btn-p" href="' + href('tasks') + '">' + T('Find another task') + ' ' + I.arrow + '</a>';
  const next = mine ? other : btn(T('Next task') + ' ' + I.arrow, 'next');
  const way = (m) => (mine && (m[4] === 'next' || m[4] === 'feed') ? other : mine && m[4] === 'mytasks' ? btn(T('Close'), close)
    : m[4] === 'profile' ? '<a class="btn-p" href="' + href('profile', 'do=add&net=' + net) + '">' + T(m[3]) + ' ' + I.arrow + '</a>'
      : m[4] === 'why' ? '<a class="btn-p" href="' + href('tasks', 'scene=restricted') + '">' + T(m[3]) + ' ' + I.arrow + '</a>'
        : btn(T(m[3]) + (m[4] === 'next' ? ' ' + I.arrow : ''), m[4]));
  const auto = row.shot === 'auto' || (STATE.tAuto != null && STATE.tAuto === row.id);
  if (st === 'review') return '<div class="tk">' + head + '<div class="tk-b">' + (auto ? '' : '<div class="prev"><span class="shot"></span><div><b>' + T('Screenshot sent') + '</b><small>' + DT.ago(tSent(row)) + '</small></div></div>')
    + '<div class="next3"><div>' + I.check + T(auto ? 'We check it by ourselves. No screenshot is needed.' : 'We check your screenshot.') + '</div><div>' + I.clock
    + (auto && (row.wait || (STATE.tAuto === row.id && STATE.tWait)) ? TF('The check usually takes up to {n} min.', { n: row.wait || STATE.tWait }) : T('Most are checked within minutes, some take longer.')) + '</div><div>' + I.wallet + T('The reward is added to your balance after approval.') + '</div></div></div>'
    + foot(next, '<div class="tk-f2"><a class="btn" href="' + href('my-tasks', 'st=pending_review') + '">' + T('Open My tasks') + '</a></div>') + '</div>';
  if (st === 'approved') return '<div class="tk">' + head + '<div class="tk-b"><div class="paid">' + ico(I.check, '#10b981', '#059669') + '<b>+' + money(row.reward) + '</b><small>' + T('Approved. The reward is on your balance.') + '</small></div></div>' + foot(next) + '</div>';
  if (st === 'rejected' || st === 'rejected-check') return '<div class="tk">' + head + '<div class="tk-b">'
    + (st === 'rejected' ? noteBox(['bad', 'The screenshot was not accepted', f[3]], row, w, { tail: TF('Attempt {n} of {max}.', { n: row.tries || 1, max: TASK_TRIES }) }) : noteBox(row.action === 'like' ? ['bad', 'We could not confirm your like', 'If you did like it, do it in the official app next time and take a new task.']
      : ['bad', 'We could not confirm your follow', 'If you did follow, do it in the official app next time and take a new task.'], row, w))
    + '</div>' + foot(st === 'rejected' ? btn(T('Try again'), 'start') : next, st === 'rejected' ? '<div class="tk-f2"><button class="btn" data-go="next">' + T('Next task') + '</button></div>' : '') + '</div>';
  if (st === 'dead') return '<div class="tk">' + head + '<div class="tk-b">' + noteBox(['', 'You reported this link as broken', 'The task is closed for you.'], row, w) + '</div>' + foot(next) + '</div>';
  if (st === 'gone') return '<div class="tk">' + head + '<div class="tk-b">' + noteBox(['', 'This task is no longer available to you', ''], row, w) + '</div>' + foot(next) + '</div>';
  if (st === 'pick' || st === 'accs' || st === 'move') { const b = axTaskBody(st, row, w, o); return '<div class="tk">' + head + b[0] + foot('', b[1]) + '</div>'; }
  const steps = stepsOf(row, o), cur = live ? (steps.find((s) => !done[s[0]]) || [''])[0] : '';
  const sign = row.action === 'react' ? '<div class="sign"><em>' + esc(tComment(row)) + '</em><div><b>' + T('Your reaction') + '</b><small>' + T(f[1]) + '</small></div></div>'
    : row.action === 'vote' ? '<div class="sign"><em>' + esc(String(tOption(row))) + '</em><div><b>' + TF('Option {n}', { n: tOption(row) }) + '</b><small>' + T(f[1]) + '</small></div></div>' : '';
  const body = {
    copy: () => (live ? '<div class="quote' + (STATE.cpHand ? ' hand' : '') + '" dir="auto" data-go="do-copy" role="button" tabindex="0" aria-label="' + T('Copy the comment') + '"><span>' + esc(tComment(row)) + '</span><i class="qb" aria-hidden="true">' + I.copy + '</i></div><div class="stp-x">' + T('Post it exactly as written. It will be checked.') + '</div>' : '<div class="stp-x">' + T('You get the text after you start.') + '</div>'),
    open: () => sign + (live ? '<div class="lrow"><a href="https://' + link + '" ' + OUT + ' data-go="do-open">' + link + '</a><a class="qb" href="https://' + link + '" ' + OUT + ' data-go="do-open" aria-label="' + TF('Open {net}', { net: name }) + '">' + I.out + '</a><button class="qb" data-copy="https://' + link + '" data-said="Link copied" aria-label="' + T('Copy the link') + '">' + I.copy + '</button></div>' : '<div class="stp-x">' + T('The link opens after you start.') + '</div>')
      + (f[1] && !sign ? '<div class="stp-x">' + T(f[1]) + '</div>' : '')
      + (live && accsOk(net).length > 1 ? '<div class="stp-x">' + axS('inApp', 0, { acc: axName(net, taskAcc(row)), net: name }) + '</div>' : ''),
    shot: () => (fe ? '<div class="ferr">' + I.warn + '<div><b>' + fill(fe[1], row, w) + '</b><span>' + fill(fe[2], row, w, noteV(o.code)) + '</span></div></div>'
      : st === 'up' ? '<div class="prev"><span class="shot"></span><div><b><bdi>' + esc(file.name) + '</bdi></b><small>' + TF('Sending… {percent}', { percent: pct(tPct()) }) + '</small></div></div>'
        : hasFile ? '<div class="prev"><span class="shot"></span><div><b><bdi>' + esc(file.name) + '</bdi></b><small>' + fsize(file.kb) + '</small></div><button class="btn" data-go="file">' + T('Change') + '</button></div>'
          : live ? '<div class="drop" data-go="file" role="button" tabindex="0">' + I.image + '<b class="d0">' + T('Drop the screenshot here or click to choose') + '</b><b class="d1">' + T('Release to add the screenshot') + '</b><small>' + T('Or paste it: Ctrl+V') + '</small></div>' : '')
      + '<ul class="req">' + [f[2]].concat(SHOT_RULES).map((x) => '<li>' + I.check + T(x) + '</li>').join('') + '</ul>'
      + (live ? '<div class="fake">' + I.warn + '<span>' + T('Fake screenshots lead to account suspension.') + '</span></div>' : ''),
    check: () => '<div class="stp-x">' + T('We check it by ourselves. No screenshot is needed.') + '</div>' + (api && api[1] ? noteBox(api, row, w, { v: noteV(o.api) }) : ''),
  };
  const cards = '<div class="stps">' + steps.map((s, i) => {
    const cls = !live ? 'pre' : done[s[0]] ? 'done' : s[0] === cur ? 'now' : 'next';
    return '<div class="stp ' + cls + (fe && s[0] === 'shot' ? ' err' : '') + '"' + (s[0] === cur ? ' data-coach="step"' : '') + '><div class="stp-h"><i class="stp-n">' + (cls === 'done' ? I.check : STEP_I[s[0]]) + '</i><b>' + T(s[1]) + '</b></div>' + body[s[0]]() + '</div>';
  }).join('') + '</div>';
  const m = o.note, top = m ? noteBox(m, row, w, { v: noteV(o.code), tail: o.code === 'hourly' && accsOk(net).length > 1 ? axS('hourly', 0, { net: name }) : o.code === 'kindday' ? kindPausedSay(row, w, (noteV('kindday') || {}).wait || '') : '' }) : '';
  const links = STATE.tAsk === 'cancel:' + row.id && !busy
    ? '<div class="tk-links ask" role="alertdialog" aria-label="' + T('Cancel this task?') + '"><span>' + T('Cancel this task?') + '</span><button class="tlink bad" data-go="cancel-yes">' + T('Yes, cancel it') + '</button><button class="tlink" data-go="cancel-no">' + T('Keep the task') + '</button></div>'
    : '<div class="tk-links"><button class="tlink" data-go="cancel"' + (busy ? ' disabled' : '') + '>' + T('Cancel task') + '</button><button class="tlink" data-go="report"' + (busy ? ' disabled' : '') + '>' + T('Link does not work') + '</button></div>';
  let main;
  const wait = (noteV(o.code || o.api) || {}).until || 0, startBtn = () => (secTo(START_AT) ? btn(TF('Start in {time}', { time: tick(START_AT, 'dur') })) : btn(T('Start') + ' · ' + money(row.reward), 'start'));
  const sendAt = st === 'wait' ? (STATE.tv && STATE.tv.until) || row.sendAt || (TASK_SAMPLE ? TASK_SAMPLE.sendAt : 0) : st === 'file' && secTo(row.sendAt) ? row.sendAt : 0;
  if (!started) main = m && m[3] ? way(m) : o.code === 'cooldown' ? (secTo(wait) ? btn(TF('Start in {time}', { time: tick(wait, 'dur') })) : startBtn()) : m ? '' : startBtn();
  else if (st === 'expired') return '<div class="tk">' + head + sum + cards + foot(btn(T('Start again'), 'start'), '', noteBox(['bad', 'Time is over', 'The comment went back to the pool. You can take the task again.'], row, w)) + '</div>';
  else if (fe) main = btn(T(fe[3]), fe[4]);
  else if (m && m[3]) main = way(m);
  else if (st === 'up') main = btn(TF('Sending… {percent}', { percent: pct(tPct()) }), '', { cls: 'busy', style: '--p:' + tPct() + '%' });
  else if (sendAt && secTo(sendAt)) main = btn(TF('Send in {time}', { time: tick(sendAt, 'dur') }));
  else if (hasFile) main = btn(T('Send for review'), 'send');
  else if (steps.some((x) => x[0] === 'shot')) main = btn(I.image + T('Add screenshot'), 'file');
  else {
    const what = T(cmt ? 'Check my comment' : row.action === 'like' ? 'Check my like' : 'Check my follow'), k = api ? api[4] : '';
    main = k === 'busy' ? btn(T('Checking…')) : k === 'wait' && secTo(wait) ? btn(TF('Check again in {time}', { time: tick(wait, 'dur') })) : k === 'again' || k === 'wait' ? btn(T('Check again'), 'apicheck')
      : k === 'next' ? next : k === 'link' ? '<a class="btn-p" href="' + href('profile', 'do=add') + '">' + T('Link account') + ' ' + I.arrow + '</a>' : btn(what, 'apicheck');
  }
  return '<div class="tk">' + head + sum + cards + foot(main, started ? links : '', top) + '</div>';
}
const reportBox = () => '<div class="ov ov2" data-go="run"><div class="ov-box sm" role="alertdialog" aria-modal="true" aria-label="' + T('Report a broken link') + '" tabindex="-1"><h3>' + T('Does the link not work?') + '</h3><p>' + T('Report it if the page does not open or the post was removed. The task will be closed for you without a reward.') + '</p><div class="ov-acts"><button class="btn" data-go="run">' + T('Keep the task') + '</button><button class="btn" data-go="reported" style="color:var(--bad-ink)">' + T('Report the link') + '</button></div></div></div>';
function fileScene(f) {
  if (f && !/^image\/(jpeg|png|webp)$/.test(f.type)) return 's-format';
  if (f && f.size > TASK_SHOT_MB * 1024 * 1024) return 's-toolarge';
  if (f) { TASK_FILE = f; STATE.file = { name: f.name || 'screenshot', kb: Math.max(1, Math.round(f.size / 1024)) }; }
  return 'task-file';
}
const START_CODE = { TASK_IN_PROGRESS: 'active', COOLDOWN: 'cooldown', SLOTS_TAKEN: 'taken', DRIP_COOLDOWN: 'taken', DAILY_LIMIT: 'daily', HOURLY_LIMIT: 'hourly', KIND_DAILY_LIMIT: 'kindday', NO_SOCIAL_ACCOUNT: 'noaccount', INVALID_ACCOUNT: 'badaccount', NOT_MAIN_ACCOUNT: 'notmain',
  MAX_ATTEMPTS: 'attempts', NO_COMMENTS: 'nocomments', OWN_ORDER: 'own', NOT_FOUND: 'notfound', ALREADY_CLAIMED: 'claimed', SUSPICIOUS: 'restricted', TASKS_PAUSED: 'paused', NETWORK_PAUSED: 'netpaused', LEVEL_REQUIRED: 'level', LEVEL_C: 'levelc', IG_ACCOUNT_PRIVATE: 'igprivate', IG_ACCOUNT_GONE: 'iggone', IG_FIRST_FOLLOWS: 'igfirst' };
const SEND_CODE = { NOT_ACTIVE: 'inactive', DUPLICATE_SCREENSHOT: 'duplicate', STATE_CHANGED: 'changed', TOO_LARGE: 'toolarge', BAD_TYPE: 'format', OFFLINE: 'network', TIMEOUT: 'network' };
const taskBusy = (what) => { STATE.tbusy = what; render(); };
const startAcc = (row) => accsOk(row.net).find((a) => a[1] === taskAcc(row)) || accCur(row.net) || null;
function taskStart(c, row) {
  STATE.done = {}; STATE.tv = null; STATE.file = null; TASK_FILE = null; STATE.sentPct = null;
  taskBusy('start');
  const from = startAcc(row);
  HOST.act('task-start', { order: row.order, account: (from && from[5] && from[5].id) || null, id: row.id }).then((r) => {
    STATE.tbusy = '';
    if (r.ok) { const d = r.data || {}; if (d.attempts_max) TASK_TRIES = d.attempts_max; c.started(d, from ? from[1] : ''); toast('Task started'); return; }
    const d = r.data || {};
    if (r.code === 'PICK_ACCOUNT_REQUIRED') { if (c.keep) c.keep(); AX.list = true; c.set('task-pick'); return; }
    const k = START_CODE[r.code] || 'server';
    if (k === 'cooldown') START_AT = DT.now() + (d.wait_sec || 1) * 1000;
    if (k === 'taken' && c.gone) c.gone(row);
    STATE.tv = k === 'cooldown' ? { until: START_AT }
      : k === 'daily' ? { tasks: n(d.limit) + gap() + pl(d.limit, 'task', 'tasks'), wait: DT.dur(d.retry_after_sec) }
        : k === 'hourly' ? { limit: d.limit, wait: DT.dur((d.retry_after_min || 60) * 60) }
          : k === 'kindday' ? { limit: d.limit, wait: DT.dur((d.retry_after_min || 60) * 60) }
          : k === 'attempts' ? { times: (d.max || TASK_TRIES) + gap() + pl(d.max || TASK_TRIES, 'time', 'times') }
            : k === 'active' && c.busyName ? { task: c.busyName(d.active), act: d.active || null }
              : k === 'notmain' && d.account ? { acc: '<bdi>' + accAt(row.net) + esc(d.account.username || '') + '</bdi>' }
                : k === 'netpaused' ? { date: DT.dayT(Date.parse(d.until) || DT.now()) }
                  : (k === 'igprivate' || k === 'iggone') && d.account ? { acc: '<bdi>' + accAt(row.net) + esc(d.account) + '</bdi>' } : null;
    c.set('e-' + k);
  });
}
function taskGo(go, c, el, row) {
  const s = c.scene();
  if (axGo(go, c, el, row)) return true;
  if (go === 'new') c.set('task-new');
  else if (go === 'pick') c.set('task-pick');
  else if (go === 'reload') location.reload();
  else if (go === 'resume') c.resume(STATE.tv && STATE.tv.act);
  else if (go === 'start') {
    if (row && accsOk(row.net).length > 1 && !startAcc(row)) { if (c.keep) c.keep(); AX.list = true; c.set('task-pick'); return true; }
    taskStart(c, row); }
  else if (go === 'do-copy') { const text = tComment(row);
    copySay(text, 'Comment copied').then((ok) => { STATE.cpHand = ok ? 0 : 1; STATE.done.copy = 1; c.set(/^(task|api)-/.test(s) ? s : 'task-run'); }); }
  else if (go === 'do-open') { STATE.done.copy = 1; STATE.done.open = 1; c.set(tsc(s).apiMode ? 'task-api' : 'task-run'); }
  else if (go === 'run') c.set('task-run');
  else if (go === 'file') { STATE.done.copy = 1; STATE.done.open = 1; taskChoose(c, el); }
  else if (go === 'send') { STATE.sentPct = 0; STATE.tv = null; c.set('task-up'); let drawn = 0;
    HOST.act('task-send', { order: row.order, file: TASK_FILE, progress: (p) => { STATE.sentPct = p; if (Date.now() - drawn > 300 && c.scene() === 'task-up') { drawn = Date.now(); render(); } } }).then((r) => {
      if (c.scene() !== 'task-up') return;
      STATE.sentPct = null;
      if (r.ok) { toast('Sent for review'); STATE.file = null; TASK_FILE = null; startPause(); c.end('review'); return; }
      if (r.code === 'TOO_EARLY') { STATE.tv = { until: DT.now() + (((r.data || {}).wait_sec) || 1) * 1000 }; c.set('task-wait'); return; }
      if (r.code === 'NO_FILE') { STATE.file = null; TASK_FILE = null; c.set('task-run'); return; }
      c.set('s-' + (SEND_CODE[r.code] || 'verifyerr'));
    }); }
  else if (go === 'apicheck') { STATE.tv = null; c.set('api-checking');
    HOST.act('task-check', { order: row.order }).then((r) => {
      if (c.scene() !== 'api-checking') return;
      const d = r.data || {};
      if (!r.ok) { c.set(r.code === 'NOT_ACTIVE' ? 's-inactive' : r.code === 'STATE_CHANGED' ? 's-changed' : 'api-busy'); return; }
      if (d.approved) { toast('Confirmed. The reward is on your balance.'); startPause(); c.end('approved'); return; }
      if (d.code === 'queued') { toast('Sent for review'); STATE.tAuto = row.id; STATE.tWait = Number(d.wait_min) || 0; startPause(); c.end('review'); return; }
      if (d.eligible === false) { c.set('task-run'); return; }
      STATE.tv = { until: DT.now() + (d.wait || 30) * 1000 };
      c.set('api-' + (API_MSG[d.code] ? d.code : 'busy'));
      if (c.sync && d.code !== 'too_fast' && d.code !== 'busy') c.sync();
    }); }
  else if (go === 'cancel') { STATE.tAsk = 'cancel:' + row.id; render(); }
  else if (go === 'cancel-no') { STATE.tAsk = ''; render(); }
  else if (go === 'cancel-yes') { STATE.tAsk = ''; STATE.done = {}; taskBusy('cancel');
    HOST.act('task-cancel', { order: row.order }).then((r) => { STATE.tbusy = '';
      if (r.ok) { toast('Task cancelled'); STATE.file = null; TASK_FILE = null; c.end('cancelled'); } else if (r.code === 'NOT_ACTIVE') c.end('refresh'); else { toast('Check your connection and try again.'); render(); } }); }
  else if (go === 'report') c.set('task-report');
  else if (go === 'reported') { STATE.done = {}; taskBusy('report');
    HOST.act('task-report', { order: row.order }).then((r) => { STATE.tbusy = '';
      if (r.ok) { toast('Thank you. The task is closed for you.'); c.end('dead'); }
      else c.set(r.code === 'REPORTS_OFF' ? 'r-off' : r.code === 'CANNOT_REPORT' ? 'r-cannot' : r.code === 'NOT_ACTIVE' ? 's-inactive' : r.code === 'STATE_CHANGED' ? 's-changed' : 'e-server'); }); }
  else if (go === 'review') c.end('refresh');
  else return false;
  return true;
}
let taskChoose = () => {
  const inp = document.createElement('input'); inp.type = 'file'; inp.accept = 'image/jpeg,image/png,image/webp';
  inp.onchange = () => { if (inp.files && inp.files[0]) PAGE.dropped(inp.files[0]); };
  inp.click();
};
const takesFile = () => !!document.querySelector('.s-task .drop');
document.addEventListener('dragenter', (e) => { if (!e.dataTransfer || ![...e.dataTransfer.types].includes('Files') || !takesFile()) return; PAGE.drag++; document.documentElement.classList.add('dragfile'); });
document.addEventListener('dragleave', () => { if (!PAGE.drag) return; PAGE.drag--; if (!PAGE.drag && !PAGE.dragScene()) document.documentElement.classList.remove('dragfile'); });
document.addEventListener('dragover', (e) => { if (PAGE.drag) e.preventDefault(); });
document.addEventListener('drop', (e) => { if (!PAGE.drag) return; e.preventDefault(); PAGE.dropped(e.dataTransfer.files[0]); });
document.addEventListener('paste', (e) => { const f = e.clipboardData && e.clipboardData.files && e.clipboardData.files[0]; if (f && takesFile()) { e.preventDefault(); PAGE.dropped(f); } });
const taskUrl = (order, what) => '/api/tasks/' + encodeURIComponent(order) + '/' + what;
SITE_ACTS['task-start'] = (a) => ask('POST', taskUrl(a.order, 'start'), a.account ? { social_account_id: a.account } : {});
SITE_ACTS['task-check'] = (a) => ask('POST', taskUrl(a.order, 'api-check'), {});
SITE_ACTS['task-cancel'] = (a) => ask('POST', taskUrl(a.order, 'cancel'), {});
SITE_ACTS['task-report'] = (a) => ask('POST', taskUrl(a.order, 'report-task'), {});
SITE_ACTS['task-move'] = (a) => ask('POST', '/api/cabinet/task/move', { order: a.order, account: a.account });
SITE_ACTS['acc-use'] = (a) => ask('POST', '/api/profile/socials/' + encodeURIComponent(a.id) + '/set-default', {});
const SHOT_LONGEST = 1920, SHOT_Q = 0.82, SHOT_MAX = 440 * 1024, SHOT_MS = 6000;
let shotCan = null;
function shotCanPrepare() {
  if (shotCan != null) return shotCan;
  let ok = !!(window.URL && URL.createObjectURL && window.crypto && crypto.subtle && window.File && File.prototype.arrayBuffer && HTMLCanvasElement.prototype.toBlob && window.Image && Image.prototype.decode);
  if (ok) try {
    const c = document.createElement('canvas'); c.width = c.height = 16;
    const g = c.getContext('2d', { willReadFrequently: true });
    g.fillStyle = 'rgb(235,20,60)'; g.fillRect(0, 0, 16, 16);
    const d = g.getImageData(0, 0, 16, 16).data; let good = 0;
    for (let i = 0; i < d.length; i += 4) if (Math.abs(d[i] - 235) <= 8 && Math.abs(d[i + 1] - 20) <= 8 && Math.abs(d[i + 2] - 60) <= 8 && d[i + 3] === 255) good++;
    ok = good >= 250;
  } catch (e) { ok = false; }
  return (shotCan = ok);
}
const shotBlob = (cv, type) => new Promise((ok) => { try { cv.toBlob(ok, type, SHOT_Q); } catch (e) { ok(null); } });
const shotHex = (buf) => Array.prototype.map.call(new Uint8Array(buf), (b) => (b < 16 ? '0' : '') + b.toString(16)).join('');
async function shotBare(blob) {
  const b = new Uint8Array(await blob.arrayBuffer());
  if (b.length < 4 || b[0] !== 0xFF || b[1] !== 0xD8) return blob;
  const keep = [b.subarray(0, 2)]; let i = 2, cut = false;
  while (i + 4 <= b.length && b[i] === 0xFF && b[i + 1] !== 0xDA) {
    const len = (b[i + 2] << 8) | b[i + 3];
    if (len < 2 || i + 2 + len > b.length) return blob;
    if (b[i + 1] === 0xE1 || b[i + 1] === 0xED || b[i + 1] === 0xFE) cut = true; else keep.push(b.subarray(i, i + 2 + len));
    i += 2 + len;
  }
  if (!cut) return blob;
  keep.push(b.subarray(i));
  return new Blob(keep, { type: 'image/jpeg' });
}
async function shotPrepare(file) {
  if (!file || !/^image\/(jpeg|png|webp)$/.test(file.type) || !shotCanPrepare()) return null;
  const url = URL.createObjectURL(file);
  try {
    const img = new Image(); img.decoding = 'async'; img.src = url;
    await img.decode();
    const w0 = img.naturalWidth, h0 = img.naturalHeight;
    if (!(w0 > 0 && h0 > 0)) return null;
    const k = Math.min(1, SHOT_LONGEST / Math.max(w0, h0)), w = Math.max(1, Math.round(w0 * k)), h = Math.max(1, Math.round(h0 * k));
    const cv = document.createElement('canvas'); cv.width = w; cv.height = h;
    const g = cv.getContext('2d'); if (!g) return null;
    g.imageSmoothingEnabled = true; g.imageSmoothingQuality = 'high';
    g.fillStyle = '#fff'; g.fillRect(0, 0, w, h);
    g.drawImage(img, 0, 0, w, h);
    let blob = await shotBlob(cv, 'image/webp');
    if (!blob || blob.type !== 'image/webp') { blob = await shotBlob(cv, 'image/jpeg'); if (blob && blob.type === 'image/jpeg') blob = await shotBare(blob); }
    cv.width = cv.height = 0;
    if (!blob || !/^image\/(webp|jpeg)$/.test(blob.type) || blob.size < 100 || blob.size > SHOT_MAX) return null;
    const hash = shotHex(await crypto.subtle.digest('SHA-256', await file.arrayBuffer()));
    return { file: new File([blob], 'screenshot.' + (blob.type === 'image/webp' ? 'webp' : 'jpg'), { type: blob.type }), hash };
  } catch (e) { return null; } finally { URL.revokeObjectURL(url); }
}
const shotReady = (file) => Promise.race([shotPrepare(file).catch(() => null), new Promise((r) => setTimeout(() => r(null), SHOT_MS))]);
const SEND_MS = 120000;
SITE_ACTS['task-send'] = (a) => (a.file ? shotReady(a.file) : Promise.resolve(null)).then((ready) => new Promise((done) => {
  if (!a.file) { done({ ok: false, status: 0, code: 'NO_FILE', data: null }); return; }
  const x = new XMLHttpRequest(), form = new FormData();
  if (ready) { form.append('prepared', '1'); form.append('orig_hash', ready.hash); form.append('screenshot', ready.file, ready.file.name); }
  else form.append('screenshot', a.file, a.file.name || 'screenshot');
  x.open('POST', taskUrl(a.order, 'submit')); x.withCredentials = true; x.timeout = SEND_MS;
  x.upload.onprogress = (e) => { if (e.lengthComputable && a.progress) a.progress(Math.min(99, Math.round(e.loaded / e.total * 100))); };
  const lost = (code) => () => done({ ok: false, status: 0, code, data: null });
  x.onerror = lost('OFFLINE'); x.onabort = lost('OFFLINE'); x.ontimeout = lost('TIMEOUT');
  x.onload = () => {
    let data = null;
    try { data = JSON.parse(x.responseText); } catch (e) {  }
    if (x.status === 401) { signedOut(); done({ ok: false, status: 401, code: 'NO_SESSION', data }); return; }
    if (x.status === 413) { done({ ok: false, status: 413, code: 'TOO_LARGE', data }); return; }
    if (x.status >= 200 && x.status < 300 && data) { done({ ok: true, status: x.status, code: '', data }); return; }
    done({ ok: false, status: x.status, code: (data && data.code) || 'SERVER', data });
  };
  x.send(form);
}));
const SS_MEDAL = { A: ['#fff1bf', '#e2b143', '#8f620f', '#3bd583', '#0a7a3c'], B: ['#ffffff', '#c6cfdb', '#687386', '#55e3cf', '#0a7068'],
  C: ['#f5f5f6', '#9d9da5', '#3c3c43', '#ff7f96', '#be123c'] };
let ssUid = 0;
const ssMedal = (g, w) => {
  const c = SS_MEDAL[g] || SS_MEDAL.C, id = 'ssm' + (++ssUid), h = Math.round(w * 1.125);
  return '<svg class="ss-medal" width="' + w + '" height="' + h + '" viewBox="0 0 40 45" role="img" aria-label="' + esc(TF('Level {g}', { g })) + '">'
    + '<defs><linearGradient id="' + id + 'r" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="' + c[0] + '"/><stop offset=".5" stop-color="' + c[1] + '"/><stop offset="1" stop-color="' + c[2] + '"/></linearGradient>'
    + '<linearGradient id="' + id + 'e" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="' + c[3] + '"/><stop offset="1" stop-color="' + c[4] + '"/></linearGradient>'
    + '<linearGradient id="' + id + 'g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".62"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
    + '<path d="M20 1.2 37.4 7.4v12.9c0 10.9-7.4 19.9-17.4 23.6C10 40.2 2.6 31.2 2.6 20.3V7.4z" fill="url(#' + id + 'r)"/>'
    + '<path d="M20 4.6 34.1 9.7v10.6c0 8.9-6 16.4-14.1 19.6C11.9 36.7 5.9 29.2 5.9 20.3V9.7z" fill="url(#' + id + 'e)"/>'
    + '<path d="M20 4.6 34.1 9.7v6.1C27.6 13.2 12.4 13.2 5.9 15.8V9.7z" fill="url(#' + id + 'g)"/>'
    + '<path d="M20 4.6 34.1 9.7v10.6c0 8.9-6 16.4-14.1 19.6C11.9 36.7 5.9 29.2 5.9 20.3V9.7z" fill="none" stroke="rgba(0,0,0,.2)" stroke-width=".8"/>'
    + '<text x="20" y="30.9" text-anchor="middle" font-size="21.5" font-weight="800" fill="#fff" stroke="rgba(0,0,0,.26)" stroke-width="1.5" paint-order="stroke">' + g + '</text></svg>';
};
const ssMs = (d) => (d ? Date.parse(String(d).length > 10 ? String(d).replace(' ', 'T') + 'Z' : d + 'T00:00:00Z') : 0);
const ssPts = (v) => n(v) + gap() + pl(v, 'point', 'points');
const ssS = (v) => String(Math.round(Number(v) || 0));
const ssSP = (v) => ssS(v) + gap() + pl(v, 'point', 'points');
const ssPrice = (t) => '$' + t.price;
const ssPct = (v) => String(v).replace('.', DT.lang() === 'en' ? '.' : ',');
const ssTasks = (k) => n(k) + gap() + pl(k, 'checked task', 'checked tasks');
const ssShut = (x) => x.grade === 'C';
const ssWord = (g) => (g === 'A' ? T('Higher pay') : g === 'B' ? T('Regular tasks') : T('No tasks'));
const ssFolName = (net) => (net === 'reddit' ? T('Karma on Reddit') : net === 'youtube' ? T('Subscribers on YouTube') : TF('Followers on {net}', { net: linkName(net) }));
const ssQualName = () => T('Work accepted');
const ssAge = (months) => (months >= 12 ? n(Math.floor(months / 12)) + gap() + pl(Math.floor(months / 12), 'year', 'years') : n(months) + gap() + pl(months, 'month', 'months'));
function ssWhyShort(x) {
  const w = x.why || {};
  if (w.k === 'paused') return TF('Paused until {date}', { date: DT.date(ssMs(w.until)) });
  if (w.k === 'restricted') return T('Your account is restricted');
  if (w.k === 'work') return TF('Work not accepted: {share}% rejected', { share: ssPct(w.share) });
  return T('The account does not work');
}
function ssWhySay(x) {
  const w = x.why || {}, name = linkName(x.net);
  if (w.k === 'paused') return TF('{net} tasks are paused until {date}: the follows sent from your account were not made.', { net: name, date: DT.date(ssMs(w.until)) });
  if (w.k === 'restricted') return T('Your account is restricted: no tasks until the restriction is lifted.');
  if (w.k === 'work') return TF('The check rejected {share}% of your {net} tasks in 30 days, so {net} tasks are closed for now. They open again once fewer than half of the tasks of 30 days are rejected.', { share: ssPct(w.share), net: name });
  return TF('The account does not work: {net} does not find it or blocked it. Link a working account to get {net} tasks again.', { net: name });
}
function ssCond(x, c) {
  const name = linkName(x.net);
  if (c.k === 'points') return [TF('{n} points or more', { n: n(c.need) }), ssSP(c.v)];
  if (c.k === 'tasks') return [TF('{n} checked tasks in 30 days', { n: n(c.need) }), n(c.v)];
  if (c.k === 'quality') return [ssQualName(c.how) + ': ' + TF('from {n}%', { n: ssPct(c.need) }), c.v == null ? '—' : ssPct(c.v) + '%'];
  if (c.k === 'nowarn') return [c.all ? T('No warning on your account in 30 days') : TF('No warning on {net} in 30 days', { net: name }), c.ok ? T('None') : TF('until {date}', { date: DT.date(ssMs(c.until)) })];
  if (c.k === 'age') return [TF('Account age from {n} months', { n: n(c.need) }), c.v == null ? T('Not known yet') : ssAge(c.v)];
  if (c.k === 'fol') return [ssFolName(x.net) + ': ' + TF('from {n}', { n: n(c.need) }), n(c.v)];
  if (c.k === 'review') return [T('No open check of your follows'), T('Waiting for a decision')];
  if (c.k === 'net') return [TF('Higher-paid tasks are open on {net}', { net: name }), T('Not yet')];
  return [TF('The account works on {net}', { net: name }), c.ok ? T('Yes') : T('No')];
}
function ssConds(x) {
  const list = x.a || [];
  if (!list.length) return '';
  const met = list.filter((c) => c.ok).length;
  return '<div class="ss-h">' + T('Conditions of level A') + '<span>' + TF('{k} of {n} met', { k: n(met), n: n(list.length) }) + '</span></div><div class="ss-conds">'
    + list.map((c) => { const [what, v] = ssCond(x, c);
      return '<div class="ss-cond' + (c.ok ? ' ok' : ' no') + '"><i>' + (c.ok ? I.check : I.minus) + '</i><span>' + what + '</span><b>' + v + '</b></div>'; }).join('') + '</div>';
}
function ssFirstMissing(x) {
  const c = (x.a || []).find((y) => !y.ok);
  if (!c) return '';
  if (c.k === 'points') return TF('{n} to level A', { n: ssPts(Math.max(1, c.need - c.v)) });
  if (c.k === 'tasks') { const k = Math.max(1, c.need - c.v); return TF('{n} more {what}', { n: n(k), what: pl(k, 'checked task', 'checked tasks') }); }
  if (c.k === 'quality') return TF('{v}% accepted, level A needs {need}%', { v: ssPct(c.v), need: ssPct(c.need) });
  if (c.k === 'nowarn') return TF('Warning until {date}', { date: DT.date(ssMs(c.until)) });
  if (c.k === 'age') return TF('Level A from {n} months of account age', { n: n(c.need) });
  if (c.k === 'review') return T('A check of your follows waits for a decision');
  if (c.k === 'net') return TF('Higher-paid tasks on {net} are not open yet', { net: linkName(x.net) });
  if (c.k === 'fol') return x.net === 'reddit' ? TF('Level A needs karma from {n}', { n: n(c.need) }) : TF('Level A needs {n} followers', { n: n(c.need) });
  return '';
}
function ssLine(t, x) {
  if (ssShut(x)) return ssWhyShort(x);
  if (x.open) return T('Higher pay is open');
  return ssFirstMissing(x) || TF('Level A opens higher pay from {price}', { price: ssPrice(t) });
}
function ssCard(P) {
  const t = P.trust;
  if (!t || !t.nets || !t.nets.length) return '';
  const price = ssPrice(t), opened = t.nets.filter((x) => x.open).map((x) => linkName(x.net));
  const rows = t.nets.map((x) => { const shut = ssShut(x);
    return '<button class="ss-row" data-fl="trust" data-tnet="' + x.net + '" aria-label="' + esc(linkName(x.net) + ': ' + (shut ? '' : x.score + ', ') + TF('Level {g}', { g: x.grade })) + '">' + plate(x.net, 'md')
      + '<span class="ss-mid"><b>' + linkName(x.net) + '</b><small' + (x.open ? ' class="ss-on"' : shut ? ' class="ss-off"' : '') + '>' + ssLine(t, x) + '</small></span>'
      + '<span class="ss-num">' + (shut ? '' : ssS(x.score)) + '</span>' + ssMedal(x.grade, 28) + '</button>'; }).join('');
  return '<section class="card s-ss" id="social-score"><div class="card-h">' + ico(I.shield, '#fb923c', '#e11d48') + '<div><h2>' + T('Social Score') + '</h2><p>'
    + (opened.length ? TF('Higher-paid tasks: {nets}', { nets: opened.join(', ') }) : TF('Level A opens higher-paid tasks from {price}', { price })) + '</p></div></div>'
    + '<div class="ss-list">' + rows + '</div><button class="ac-more" data-fl="trust" data-tnet="how">' + I.info + '<span>' + T('How Social Score works') + '</span>' + I.chev + '</button></section>';
}
function ssChip(P, net, name) {
  const t = P.trust, x = t && t.nets ? t.nets.find((y) => y.net === net) : null;
  return x && x.account && String(x.account.username).toLowerCase() === String(name).toLowerCase() ? '<span class="ss-chip" title="' + esc('Social Score' + (ssShut(x) ? '' : ' ' + x.score)) + '">' + ssMedal(x.grade, 16) + '</span>' : '';
}
function ssSay(t, x) {
  const name = linkName(x.net), price = ssPrice(t);
  if (ssShut(x)) return ['ss-bad', ssWhySay(x)];
  if (x.open) return ['ss-ok', TF('Higher-paid tasks on {net} are open to you, from {price}, on top of the regular ones.', { net: name, price })];
  return ['', TF('Regular tasks on {net} are open to you. Level A adds higher-paid ones from {price}: what is still missing is marked below.', { net: name, price })];
}
function ssLevels(t, x) {
  const price = ssPrice(t), here = { A: 0, B: 1, C: 2 }[x.grade] ?? 1;
  const pc = (x.a || []).find((c) => c.k === 'points'), ac = (x.a || []).find((c) => c.k === 'age');
  const askA = pc ? TF('from {n} points and the conditions of the work', { n: n(pc.need) }) : ac ? TF('Account age from {n} months', { n: n(ac.need) }) : TF('from {n} points and the conditions of the work', { n: n(t.cut_a) });
  const rows = [['A', TF('Higher-paid tasks from {price}, on top of the regular ones', { price }), askA],
    ['B', T('Regular tasks'), T('every working account, newcomers too')],
    ['C', T('No tasks on this network'), T('the account does not work, is paused or restricted, or most of its work is rejected')]];
  return '<div class="ss-lvl">' + rows.map((r, i) => '<div class="ss-lvr' + (i === here ? ' on' : '') + (i === 0 ? ' pay' : '') + (i === 2 ? ' off' : '') + '"><span class="ss-lvs">' + ssMedal(r[0], 26) + '</span>'
    + '<span class="ss-lvt"><b>' + r[1] + '</b><small>' + r[2] + '</small></span>' + (i === here ? '<span class="ss-here">' + T('You are here') + '</span>' : '') + '</div>').join('') + '</div>';
}
const SS_UNIT = {
  age: (v) => (v >= 12 ? TF('from {n} yr', { n: v / 12 }) : TF('from {n} mo', { n: v })),
  followers: (v) => TF('from {n}', { n: n(v) }),
  same: (v) => (v ? T('1 swap') : T('no swap')),
  quality: (v) => TF('from {n}%', { n: ssPct(v) })
};
function ssLadder(p, plus) {
  if (!p.ladder) return '';
  const unit = SS_UNIT[p.k === 'karma' ? 'followers' : p.k];
  return '<div class="ss-lad">' + p.ladder.map(([at, pts]) => '<span' + (p.pts >= pts && !p.few ? ' class="on"' : '') + '><i></i><em>' + unit(at) + (plus ? '<small>' + n(pts) + '</small>' : '') + '</em></span>').join('') + '</div>';
}
const ssFactor = (label, value, p) => '<div class="ss-f"><div class="ss-fh"><b>' + label + '</b><span>' + n(p.pts) + '<small> / ' + n(p.max) + '</small></span></div><p>' + value + '</p>' + ssLadder(p) + '</div>';
function ssParts(t, x) {
  const name = linkName(x.net), acc = [], work = [];
  for (const p of x.parts || []) {
    if (p.k === 'age') acc.push(ssFactor(TF('Age of the {net} account', { net: name }), p.since ? TF('{age}, since {month}', { age: ssAge(p.months), month: DT.monY(ssMs(p.since)) }) : T('Not known yet: counted once the date is read'), p));
    else if (p.k === 'followers' || p.k === 'karma') acc.push(ssFactor(ssFolName(x.net), p.off ? T('Not counted on Reddit yet: these points go to every account') : n(p.value), p));
    else if (p.k === 'same') acc.push(ssFactor(T('Same account'), p.count ? p.list.map((r) => TF('{name} swapped, counts until {date}', { name: '<bdi>' + atOf(x.net) + esc(r.username) + '</bdi>', date: DT.date(ssMs(r.back)) })).join('<br>')
      : TF('{net} account not swapped in 30 days', { net: name }), p));
    else if (p.k === 'quality') work.push(ssFactor(ssQualName(p.how), p.few ? TF('{tasks} of {need} checked so far: 150 points until then', { tasks: n(p.tasks), need: ssTasks(p.need) })
      : TF('{share}% of {tasks}', { share: ssPct(p.share), tasks: ssTasks(p.tasks) }), p));
    else if (p.k === 'nowarn') work.push(ssFactor(T('No warnings on the network'), p.until ? (p.all ? TF('Warning on your account, counts until {date}', { date: DT.date(ssMs(p.until)) }) : TF('Warning on {net}, counts until {date}', { net: name, date: DT.date(ssMs(p.until)) })) : TF('No warning on {net} in 30 days', { net: name }), p));
  }
  return '<div class="ss-h">' + TF('The {net} account', { net: name }) + '<span>' + TF('{n} of {max}', { n: n(x.sums.account), max: 400 }) + '</span></div><div class="ss-fs">' + acc.join('') + '</div>'
    + '<div class="ss-h">' + T('The work of 30 days') + '<span>' + TF('{n} of {max}', { n: n(x.sums.work), max: 400 }) + '</span></div><div class="ss-fs">' + work.join('') + '</div>';
}
function ssYou(t) {
  const L = { email: T('Email confirmed'), card: T('About you card') }, GO = { email: 'data-fl="mail"', card: 'data-fl="card"' };
  return '<div class="ss-you">' + ((t.person || {}).parts || []).map((p) => { const ok = p.pts >= p.max, go = !ok && GO[p.k];
    return '<' + (go ? 'button type="button" ' + go : 'span') + ' class="ss-y' + (ok ? ' on' : '') + '"><i>' + (ok ? I.check : I.plus) + '</i><span>' + L[p.k] + '</span><b>' + (ok ? n(p.pts) : '+' + n(p.max)) + '</b></' + (go ? 'button' : 'span') + '>'; }).join('') + '</div>';
}
function ssScale(t, x) {
  const pc = (x.a || []).find((c) => c.k === 'points');
  const pct = Math.max(0, Math.min(100, x.score / 10)), a = pc ? Number(pc.need) : 0, m = SS_MEDAL[x.grade] || SS_MEDAL.B;
  return '<div class="ss-scale" aria-hidden="true"><div class="ss-sc-track"><i style="width:' + pct + '%;background:' + m[3] + '"></i>' + (a > 0 && a < 1000 ? '<u style="left:' + a / 10 + '%"></u>' : '') + '</div>'
    + (a > 0 && a < 1000 ? '<div class="ss-sc-l"><span style="left:' + a / 10 + '%"' + (x.grade === 'A' ? ' class="ss-sc-on"' : '') + '>A</span></div>' : '') + '</div>';
}
function ssNet(t, x, f) {
  const name = linkName(x.net), say = ssSay(t, x), shut = ssShut(x), more = !!(f && f.more);
  return '<div class="ss-head">' + ssMedal(x.grade, 54) + '<div class="ss-hl"><span class="ss-acc">' + plate(x.net, 'sm') + '<bdi>' + atOf(x.net) + esc(x.account.username) + '</bdi></span>'
    + '<b>' + TF('Level {g}', { g: x.grade }) + ' · ' + ssWord(x.grade) + '</b>' + (shut ? '' : '<small>' + TF('{n} of 1000 points', { n: ssS(x.score) }) + '</small>' + ssScale(t, x)) + '</div></div>'
    + '<p class="ss-say' + (say[0] ? ' ' + say[0] : '') + '">' + say[1] + '</p>'
    + (x.open ? '<a class="btn-p ss-go" href="' + href('tasks', 'net=' + x.net) + '">' + TF('Find {net} tasks', { net: name }) + ' ' + I.arrow + '</a>' : '')
    + (shut ? '' : ssConds(x))
    + '<div class="ss-h">' + T('What each level gives') + '</div>' + ssLevels(t, x)
    + (shut ? '' : '<button type="button" class="ss-more" data-go="ss-more" aria-expanded="' + more + '"><span>' + TF('What makes your {n}', { n: ssSP(x.score) }) + '</span>' + I.chev + '</button>')
    + (more && !shut ? '<div class="ss-sum"><span><small>' + TF('{net} account', { net: name }) + '</small><b>' + n(x.sums.account) + '</b><em>' + TF('of {n}', { n: 400 }) + '</em></span><i>+</i>'
      + '<span><small>' + T('Work') + '</small><b>' + n(x.sums.work) + '</b><em>' + TF('of {n}', { n: 400 }) + '</em></span><i>+</i>'
      + '<span><small>' + T('Profile') + '</small><b>' + n(x.sums.person) + '</b><em>' + TF('of {n}', { n: 200 }) + '</em></span><i>=</i>'
      + '<span class="ss-tot"><small>' + T('Social Score') + '</small><b>' + ssS(x.score) + '</b><em>' + TF('of {n}', { n: 1000 }) + '</em></span></div>'
      + ssParts(t, x)
      + '<div class="ss-h">' + T('Your PR.SOCIAL profile') + '<span>' + T('the same for every network') + '</span></div>' + ssYou(t) : '')
    + '<p class="ss-note">' + (t.at ? TF('Updated {time}; the next update {next}.', { time: DT.dayT(ssMs(t.at)), next: DT.dayT(ssMs(t.next_at)) }) + ' ' : '') + T('Each network is scored on its own: a weak account in one network does not affect the others.') + '</p>';
}
function ssHow(t) {
  const price = ssPrice(t);
  const LAD = { age: [[1, 200]], followers: [[20, 25], [50, 50], [100, 75], [200, 100]], same: [[1, 50], [0, 100]], quality: [[90, 150], [95, 250], [98, 300]] };
  const f = (k, label, hint, max) => '<div class="ss-f"><div class="ss-fh"><b>' + label + '</b><span>' + TF('up to {n}', { n: n(max) }) + '</span></div><p>' + hint + '</p>' + ssLadder({ k, pts: 0, ladder: LAD[k] }, true) + '</div>';
  const lv = (g, say, small) => '<div class="ss-lvr' + (g === 'A' ? ' pay' : g === 'C' ? ' off' : '') + '"><span class="ss-lvs">' + ssMedal(g, 26) + '</span><span class="ss-lvt"><b>' + say + '</b><small>' + small + '</small></span></div>';
  const tkA = Math.max(0, ...(t.rules || []).map((r) => Number(r.tasks) || 0));
  const rules = (t.rules || []).map((r) => '<tr><th>' + plate(r.net, 'sm') + '<span>' + linkName(r.net) + '</span></th><td>' + TF('from {n} mo', { n: r.age }) + '</td><td>' + (r.fol ? TF('from {n}', { n: n(r.fol) }) + ' ' + (r.net === 'reddit' ? T('karma') : T('followers')) : '—') + '</td><td>'
    + (r.quality ? TF('from {n}%', { n: ssPct(r.quality) }) : '—') + '</td></tr>').join('');
  return '<p class="ss-lead">' + T('Social Score shows how much the site trusts your account on each network, from 0 to 1000: the account itself, your work of the last 30 days, and your PR.SOCIAL profile. It is counted every 12 hours, and at once when you link an account.') + '</p>'
    + '<div class="ss-h">' + T('What each level gives') + '</div><div class="ss-lvl">'
    + lv('A', TF('Higher-paid tasks from {price}, on top of the regular ones', { price }), TF('from {n} points and the conditions of the work', { n: n(t.cut_a) }))
    + lv('B', T('Regular tasks'), T('every working account, newcomers too'))
    + lv('C', T('No tasks on this network'), T('the account does not work, is paused or restricted, or most of its work is rejected')) + '</div>'
    + (rules ? '<div class="ss-h">' + T('Level A on each network') + '</div><div class="ss-rules"><table><thead><tr><th></th><th>' + T('Account age') + '</th><th>' + T('Followers') + '</th><th>' + T('Work accepted') + '</th></tr></thead><tbody>' + rules + '</tbody></table></div>'
      + '<p class="ss-note">' + (tkA > 0 ? TF('Level A also needs {n} checked tasks in 30 days and no warning on the network.', { n: n(tkA) }) : T('Level A also needs no warning on the network.')) + '</p>' : '')
    + '<div class="ss-h">' + T('The account on the network') + '<span>' + TF('up to {n}', { n: 400 }) + '</span></div><div class="ss-fs">'
    + f('age', T('Age of the account'), T('An account older than a month on its network gets all these points the moment it is linked. A younger one gets them when it turns a month old.'), 200)
    + f('followers', T('Followers'), T('How many followers the account has. Updated when the account is checked. Not counted on Reddit yet: these points go to every account.'), 100)
    + f('same', T('Same account'), T('The account of this network was not unlinked or replaced in the last 30 days.'), 100) + '</div>'
    + '<div class="ss-h">' + T('The work of 30 days') + '<span>' + TF('up to {n}', { n: 400 }) + '</span></div><div class="ss-fs">'
    + f('quality', T('Work accepted'), T('The share of your tasks of the last 30 days that were accepted. Under 20 checked tasks, 150 points are counted.'), 300)
    + '<div class="ss-f"><div class="ss-fh"><b>' + T('No warnings on the network') + '</b><span>' + TF('up to {n}', { n: 100 }) + '</span></div><p>' + T('No warning on this network in the last 30 days. A warning affects the score for 30 days.') + '</p></div></div>'
    + '<div class="ss-h">' + T('Your PR.SOCIAL profile') + '<span>' + TF('up to {n}', { n: 200 }) + '</span></div>'
    + '<p class="ss-lead ss-sm">' + T('The same for every network: a confirmed email 100, the About you card 100.') + '</p>'
    + '<p class="ss-note">' + T('Each network is scored on its own: a weak account in one network does not affect the others.') + ' ' + T('Networks without a level give every working account regular tasks.') + '</p>';
}
function ssView(P, f) {
  const t = P.trust;
  if (!t || !t.nets) return '';
  const cur = f.net === 'how' ? 'how' : (t.nets.some((x) => x.net === f.net) ? f.net : ((t.nets[0] || {}).net || 'how'));
  const bar = '<div class="ss-tabs"><div class="ss-seg" role="tablist">' + t.nets.map((x) => '<button type="button" role="tab" data-go="ss-net" data-v="' + x.net + '" aria-selected="' + (cur === x.net) + '" aria-label="' + esc(linkName(x.net) + ': ' + TF('Level {g}', { g: x.grade })) + '">' + plate(x.net, 'sm') + '<span class="ss-tn">' + linkName(x.net) + '</span>' + ssMedal(x.grade, 18) + '</button>').join('')
    + '</div><button type="button" class="ss-x ss-how" data-go="ss-net" data-v="how" aria-pressed="' + (cur === 'how') + '" aria-label="' + esc(T('How it works')) + '" title="' + esc(T('How it works')) + '">' + I.info + '</button>'
    + '<button type="button" class="ss-x" data-go="close" aria-label="' + esc(T('Close')) + '">' + I.x + '</button></div>';
  return bar + '<div class="ss-body">' + (cur === 'how' ? '<h3 class="ss-title">' + T('How it works') + '</h3>' + ssHow(t) : ssNet(t, t.nets.find((x) => x.net === cur), f)) + '</div>';
}
function ssLinked(ts) {
  if (!ts || ts.score == null) return '';
  const name = linkName(ts.net), price = '$' + ts.price, lines = [];
  if (ts.open) lines.push([I.check, TF('Higher-paid tasks on {net} are open to you, from {price}, on top of the regular ones.', { net: name, price })]);
  else {
    if (ts.age && ts.age.pts) lines.push([I.star, ts.age.months != null ? TF('Account age {age}: +{n}', { age: ssAge(ts.age.months), n: ssPts(ts.age.pts) }) : TF('Account age not known yet: +{n} for now', { n: ssPts(ts.age.pts) })]);
    if (ts.few > 0) lines.push([I.lock, TF('For level A: {n} more {what}, almost none rejected by the check.', { n: n(ts.few), what: pl(ts.few, 'checked task', 'checked tasks') })]);
    if (ts.toA > 0) lines.push([I.info, TF('<b>{n}</b> more to level A: it opens higher-paid tasks on {net}, from {price}.', { n: ssPts(ts.toA), net: name, price })]);
  }
  return '<div class="ss-link">' + ssMedal(ts.grade, 40) + '<div><b>' + TF('Social Score with this account: {n}', { n: ssS(ts.score) }) + '</b><small>' + TF('Level {g}', { g: ts.grade }) + ' · ' + ssWord(ts.grade) + '</small></div></div>'
    + (lines.length ? '<div class="next3">' + lines.map(([i, s]) => '<div>' + i + '<span>' + s + '</span></div>').join('') + '</div>' : '');
}
function sc(u) {
  const s = STATE.scene || 'feed', o = Object.assign({ feed: 'list', menu: '' }, tsc(s));
  if (s.startsWith('feed-')) { o.feed = s.slice(5); if (['nets', 'types', 'sort'].includes(o.feed)) { o.menu = o.feed; o.feed = 'list'; } if (['net', 'one', 'two', 'many'].includes(o.feed)) o.feed = 'list'; }
  else if (s === 'restricted' || s === 'paused') o.feed = s;
  else if (s === 'hp-lock') o.sheet = 'hp';
  else if (PAGE.sceneFeed && PAGE.sceneFeed(s)) o.feed = PAGE.sceneFeed(s);
  if (PAGE.sceneMenu && PAGE.sceneMenu(s)) o.menu = PAGE.sceneMenu(s);
  return o;
}
function curNet(o, w) {
  if (w.linked.length === 1 && !STATE.net) return w.linked[0][0];
  return STATE.net || (PAGE.sceneNet ? PAGE.sceneNet(o) : '') || '';
}
function curRow(s2, o) {
  return (STATE.sel && s2.row(STATE.sel)) || (PAGE.sceneRow && PAGE.sceneRow(s2, o)) || s2.rows[0];
}
function stepRow(s2, row, d) {
  const i = row ? s2.ids.indexOf(row.id) : -1, k = Math.min(s2.ids.length - 1, Math.max(0, i + d));
  if (k === i || s2.ids[k] == null) return false;
  STATE.sel = s2.ids[k]; STATE.page = Math.floor((s2.base + k) / PER) + 1;
  return true;
}
const pzTitle = () => T('A break to keep your accounts safe'), pzWhy = () => T('Social networks restrict accounts that do too much in an hour. Tasks open in portions, and the next ones open when the timer ends.');
const PZ_SHOW = 3, PZ_SHOW_LIST = 2;
const pausedIn = (w, net) => { const by = {};
  w.paused.forEach((p) => { if (net && p.net !== net) return; const k = p.net + ' ' + kindKey(p.action, p.net) + (p.day ? ' day' : ''); if (!by[k] || p.until < by[k].until) by[k] = p; });
  return Object.values(by).sort((x, y) => x.until - y.until); };
function pzRows(w, list, show) {
  const all = STATE.pzAll || list.length <= show + 1, rows = all ? list : list.slice(0, show);
  return '<div class="pz-rows">' + rows.map((p) => '<div class="pz-r">' + plate(p.net, 'sm') + '<span class="pz-m"><b>' + T(kindOf(p.action, p.net)[0]) + ' · ' + w.name(p.net) + '</b><small>'
    + (p.day ? dayLimitSay(p.limit) : hourLimitSay(p.limit)) + (!p.day && accsOk(p.net).length > 1 ? ' ' + axS('hourly', 0, { net: w.name(p.net) }) : '') + '</small></span>'
    + '<span class="pz-t">' + I.clock + tick(p.until, 'dur') + '</span></div>').join('')
    + (all ? '' : '<button class="pz-more" data-go="pz-all">' + T('Show all') + ' (' + n(list.length) + ')' + I.down + '</button>') + '</div>';
}
const breakStrip = (w, net) => { const list = pausedIn(w, net);
  return list.length ? '<div class="feed-notes"><div class="pz"><div class="pz-h">' + I.clock + '<b>' + pzTitle() + '</b></div>' + pzRows(w, list, PZ_SHOW_LIST) + '</div></div>' : ''; };
const netBreak = (w, k) => (w.count(k) ? null : pausedIn(w, k)[0] || null);
const openSay = (w, x, say, room) => { const b = netBreak(w, x[0]);
  return b ? '<span class="pz-c">' + I.clock + (room ? tick(b.until, 'dur') : secTo(b.until) <= 99 * 60 ? tick(b.until, 'min') : '') + '</span>' : say(x[2]); };
const netPausedOf = (w, net) => (w.netPaused || []).filter((p) => (!net || p.net === net) && p.until > DT.now());
const netPauseStrip = (w) => netPausedOf(w, '').map((p) => '<div class="feed-notes"><div class="strip warn">' + I.clock + '<span><b>' + TF('{net} tasks are paused until {date}: the follows sent from your account were not made.', { net: w.name(p.net), date: DT.dayT(p.until) }) + '</b> ' + TF('{net} does not show the follows made from your account. Usually this means that {net} has limited your account. Open any profile on {net} and check that your follow stays. Other networks work as usual.', { net: w.name(p.net) }) + '</span></div></div>').join('');
const workBase = (v, set, row) => ({ scene: () => STATE.scene, set, keep: () => { if (!STATE.tkeep && row) STATE.tkeep = row; }, pin: () => { if (!STATE.net && v.net) STATE.net = v.net; } });
function scopeBar(w, net) {
  if (w.linked.length < 2) return '';
  const cap = window.innerWidth < 340 ? 2 : window.innerWidth < 520 ? 3 : 5, shown = w.linked.slice(0, cap), hidden = w.linked.slice(cap), others = hidden.length + w.locked.length;
  const far = net && !shown.some((x) => x[0] === net) ? net : '';
  const slot = (cls, attr, top, bottom) => '<button class="sl' + cls + '" ' + attr + (attr.startsWith('data-net') ? ' aria-pressed="' + / on/.test(cls) + '"' : ' aria-haspopup="dialog"') + '>' + top + '<small>' + bottom + '</small></button>';
  return '<div class="scope" data-coach="scope" style="--n:' + (1 + shown.length + (others ? 1 : 0)) + '">'
    + slot(net ? ' all' : ' all on', 'data-net=""', '<span class="sl-a">' + I.layers + '</span>', T('All~networks'))
    + shown.map((x) => slot(x[0] === net ? ' on' : '', 'data-net="' + x[0] + '" aria-label="' + x[1] + '"', plate(x[0], 'xs'), openSay(w, x, cnt))).join('')
    + (others ? (far ? slot(' on', 'data-go="nets" aria-label="' + T('Networks') + '"', plate(far, 'xs', w.isLocked(far)), (w.isLocked(far) ? cnt(w.count(far)) : openSay(w, [far, w.name(far), w.count(far)], cnt)) + I.down)
      : slot(' more', 'data-go="nets" aria-label="' + T('Networks') + '"', '<span class="sl-a">' + I.dots + '</span>', '<bdi>+' + others + '</bdi>')) : '') + '</div>';
}
let allPen = null;
function fitAllRow() {
  const b = document.querySelector('.nrow[data-net=""] b'); if (!b) return;
  const full = T('All networks'); b.textContent = full;
  const room = b.clientWidth; if (!room) return;
  const cs = getComputedStyle(b); allPen = allPen || document.createElement('canvas').getContext('2d'); allPen.font = cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily;
  const widest = Math.max(0, ...full.split(/\s+/).map((w) => allPen.measureText(w).width));
  if (widest > room || b.scrollHeight > b.clientHeight + 1) b.textContent = T('All~networks');
}
FIT.push(fitAllRow);
function fitAllPlace() {
  const s = document.querySelector('.scope .sl.all small'); if (!s) return;
  s.classList.remove('fit1', 'fit2');
  const over = () => { const r = document.createRange(); r.selectNodeContents(s); const cs = getComputedStyle(s);
    return r.getBoundingClientRect().width > s.getBoundingClientRect().width - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight) - 0.25; };
  if (over()) { s.classList.add('fit1'); if (over()) s.classList.replace('fit1', 'fit2'); }
}
FIT.push(fitAllPlace);
const surfRow = (u) => (u.surfOn ? '<a class="prow sf" href="' + href('tools', 'view=surf') + '">' + ico(I.globe, '#f97316', '#ea580c', 'sm') + '<div><b>' + T('Surfing') + '</b><small>' + T('Visits to websites') + '</small></div>' + I.chev + '</a>' : '');
const surfWay = (u) => (u.surfOn ? '<a class="esurf" href="' + href('tools', 'view=surf') + '">' + I.globe + '<span><b>' + T('Surfing') + '</b><small>' + T('Websites of advertisers, paid for each visit') + '</small></span>' + I.chev + '</a>' : '');
const premRow = (u) => { const paused = PREMIUM.paused && PREMIUM.paused > DT.now();
  return '<a class="prow" href="' + href('premium') + '">' + ico(I.star, '#8b5cf6', '#d946ef', 'sm') + '<div><b>' + T('Premium tasks') + '</b><small>' + (paused ? TF('Paused until {date}', { date: DT.dayT(PREMIUM.paused) }) : u.trusted ? TF('{n} open, up to {sum} each', { n: PREMIUM.open, sum: usd(PREMIUM.top) }) : T('Open after your first withdrawal')) + '</small></div>' + (u.trusted && !paused ? I.chev : I.lock) + '</a>'; };
function hpRow(u, w) {
  const h = w.hp; if (!h) return '';
  const nets = w.linked.map((x) => x[0]), access = nets.filter((k) => h.levels[k] && h.levels[k].open), open = nets.reduce((s, k) => s + (h.open[k] || 0), 0);
  const lockedNets = nets.filter((k) => h.locked[k] && h.locked[k].n).sort((a, b) => h.locked[b].n - h.locked[a].n);
  if (!access.length && !lockedNets.length) return '';
  const first = lockedNets[0], sub = access.length ? (open ? TF('{n} open now, from {sum}', { n: open, sum: money(h.top) }) : T('None right now, you will see them first'))
    : TF('Level {g} on {net} opens them', { g: h.locked[first].level, net: w.name(first) });
  return '<button class="prow hpw" data-go="' + (access.length ? 'hp-filter' : 'hp-lock') + '" data-net="' + (access.length ? '' : first) + '">' + ssMedal(access.length ? h.levels[access[0]].grade : h.locked[first].level, 26) + '<div><b>' + T('Higher-paid tasks') + '</b><small>' + sub + '</small></div>' + (access.length ? I.chev : I.lock) + '</button>';
}
function hpStrip(w, net, sc_) {
  const h = w.hp, rows = sc_.locked || []; if (!h || h.hide || !rows.length) return '';
  const lv = rows.some((r) => r.level === 'B') ? 'B' : 'A', top = Math.max(...rows.map((r) => r.reward || 0)), open = !!STATE.hpOpen;
  return '<div class="feed-notes hp-notes"><button class="strip hp-head" data-go="hp-strip" aria-expanded="' + open + '">' + I.lock + '<span class="hp-t"><span>' + T('Higher pay') + '</span><b>' + plF(rows.length, '{n} task up to {sum}', '{n} tasks up to {sum}', { n: '<span class="n">' + n(rows.length) + '</span>', sum: money(top) }) + ' <em class="hp-lv2">' + TF('level {g} opens them', { g: lv }) + '</em></b></span>' + I.down + '</button></div>'
    + (open ? '<div class="rows hp-rows">' + rows.slice(0, 10).map((r) => '<button class="trow lk-row" data-lock="' + r.id + '">' + plate(r.net, 'sm') + '<span class="tr-m"><b>' + labelOf(r, w) + '</b>' + metaLine('@••••••••', TF('level {g}', { g: r.level }) + ' · ' + TF('{n} left', { n: cntN(r.left) })) + '</span><span class="tr-r">' + money(r.reward) + '<em class="tr-hp lk-mark">' + I.lock + '<b>' + r.level + '</b>' + '</em></span></button>').join('') + '</div>' : '');
}
function hpSheet(w, sc_) {
  const r = STATE.hpLock ? sc_.lock(STATE.hpLock) : null, net = r ? r.net : STATE.hpNet, h = w.hp || { locked: {}, levels: {} }, lk = h.locked[net] || { n: 0, top: 0, level: 'B' };
  if (!net) return '';
  const lv = h.levels[net] || null, nm = w.name(net), level = r ? r.level : lk.level, pay = r ? r.reward : lk.top;
  return '<div class="ov" data-go="feed"><div class="ov-box" role="dialog" aria-modal="true" aria-label="' + T('Higher-paid task') + '" tabindex="-1"><div class="grab"></div><div class="tk-h">' + plate(net, 'md') + '<div><h2>' + (r ? T('Higher-paid task') : TF('Higher-paid tasks on {net}', { net: nm })) + '</h2><p>' + (r ? labelOf(r, w) : plF(lk.n, '{n} task up to {sum}', '{n} tasks up to {sum}', { n: n(lk.n), sum: money(lk.top) })) + '</p></div><button class="xbtn" data-go="feed" aria-label="' + T('Close') + '">' + I.x + '</button></div>'
    + '<div class="tk-b"><div class="sum two"><div><span>' + T('Pays') + '</span><b>' + money(pay) + '</b></div><div><span>' + T('Opens at level') + '</span><b class="hp-lv">' + ssMedal(level, 18) + '<em>' + level + '</em></b></div>'
    + '<div><span>' + T('Your level') + '</span><b class="hp-lv">' + (lv ? ssMedal(lv.grade, 18) + '<em>' + lv.grade + ' · ' + n(lv.score) + '</em>' : '—') + '</b></div><div><span>' + T('Network') + '</span><b>' + nm + '</b></div></div>'
    + '<div class="note">' + I.lock + '<div><b>' + TF('Opens when your {net} account reaches level {g}', { net: nm, g: level }) + '</b><p>' + T('Social Score shows what is still missing and how to get there. Regular tasks stay open meanwhile.') + '</p></div></div></div>'
    + '<div class="tk-f"><a class="btn-p" href="' + href('profile', 'do=trust&net=' + net) + '">' + T('Open Social Score') + ' ' + I.arrow + '</a><button class="tlink" data-go="hp-hide">' + T(h.hide ? 'Show closed tasks' : 'Do not show closed tasks') + '</button></div></div></div>';
}
function netList(u, w, net) {
  const r = (x, lk) => '<button class="nrow' + (x[0] === net ? ' on' : '') + '" data-net="' + x[0] + '" aria-pressed="' + (x[0] === net) + '">' + plate(x[0], 'sm', lk) + '<b>' + x[1] + '</b><small>' + (lk ? n(x[2]) : openSay(w, x, n, 1)) + '</small></button>';
  return '<aside class="card s-nets" data-coach="scope"><div class="card-h">' + ico(I.globe, '#14b8a6', '#0ea5e9') + '<div><h2>' + T('Networks') + '</h2><p>' + (w.locked.length ? TF('{n} linked, {m} to link', { n: w.linked.length, m: w.locked.length }) : TF('{n} linked', { n: w.linked.length })) + '</p></div></div><div class="nrows">'
    + (w.linked.length > 1 ? '<button class="nrow' + (net ? '' : ' on') + '" data-net="" aria-pressed="' + !net + '"><span class="sl-a">' + I.layers + '</span><b>' + T('All networks') + '</b><small>' + n(w.total) + '</small></button>' : '')
    + w.linked.map((x) => r(x, 0)).join('') + (w.locked.length ? '<div class="nsep">' + T('Link an account to open') + '</div>' + w.locked.map((x) => r(x, 1)).join('') : '') + '</div>' + surfRow(u) + premRow(u) + hpRow(u, w) + '</aside>';
}
function netsSheet(u, w, net) {
  const tile = (x, lk) => '<button class="nt' + (x[0] === net ? ' on' : '') + '" data-net="' + x[0] + '" aria-label="' + x[1] + '">' + plate(x[0], '', lk) + tileName(SHORT[x[0]] || x[1]) + '<small>' + (lk ? n(x[2]) : openSay(w, x, n)) + '</small></button>';
  return '<div class="ov" data-go="feed"><div class="ov-box" role="dialog" aria-modal="true" aria-label="' + T('Networks') + '" tabindex="-1"><div class="grab"></div><div class="tk-h"><div><h2>' + T('Networks') + '</h2><p>' + T('Choose where to work') + '</p></div><button class="xbtn" data-go="feed" aria-label="' + T('Close') + '">' + I.x + '</button></div><div class="ns">'
    + '<button class="nall' + (net ? '' : ' on') + '" data-net="" aria-pressed="' + !net + '"><span class="sl-a">' + I.layers + '</span><span class="nall-t"><b>' + T('All networks') + '</b><small>' + n(w.total) + gap() + pl(w.total, 'task', 'tasks') + '</small></span>' + (net ? '' : '<i>' + I.check + '</i>') + '</button>'
    + '<div class="ns-t">' + T('Your networks') + '</div><div class="ns-g">' + w.linked.map((x) => tile(x, 0)).join('') + '</div>'
    + (w.locked.length ? '<div class="ns-t">' + T('Link an account to open') + '</div><div class="ns-g">' + w.locked.map((x) => tile(x, 1)).join('') + '</div>' : '') + '</div>' + surfRow(u) + premRow(u) + hpRow(u, w) + '</div></div>';
}
function optList(kind, o, w, net) {
  const sc_ = feedScope(Object.assign({}, o), w, net), act = STATE.action;
  const row = (attr, on, label, num) => '<button class="opt' + (on ? ' on' : '') + '" ' + attr + '><b>' + label + '</b>' + (num != null ? '<small>' + n(num) + '</small>' : '') + '<i>' + (on ? I.check : '') + '</i></button>';
  if (kind === 'sort') return row('data-sort="reward"', STATE.sort !== 'new', T('Top reward')) + row('data-sort="new"', STATE.sort === 'new', T('Newest'));
  const kinds = Object.keys(sc_.types), hp = (sc_.hp || 0) > 0 || act === 'hp', closed = (sc_.locked || []).length > 0 || (w.hp && w.hp.hide);
  return row('data-act="all"', act === 'all', T('All types'), sc_.total) + (hp ? row('data-act="hp"', act === 'hp', T('Higher pay'), sc_.hp || 0) : '')
    + kinds.sort((a, b) => sc_.types[b] - sc_.types[a]).map((a) => row('data-act="' + a + '"', act === a, T(kindOf(a)[0]), sc_.types[a])).join('')
    + (closed ? '<button class="opt hp-hide" data-go="hp-hide" aria-pressed="' + !!(w.hp && w.hp.hide) + '"><b>' + T('Hide the ones closed to my level') + '</b><i>' + (w.hp && w.hp.hide ? I.check : '') + '</i></button>' : '');
}
function menuSheet(kind, o, w, net) {
  return '<div class="ov" data-go="feed"><div class="ov-box" role="dialog" aria-modal="true" aria-label="' + T(kind === 'sort' ? 'Sort by' : 'Type of task') + '" tabindex="-1"><div class="grab"></div><div class="tk-h"><div><h2>' + T(kind === 'sort' ? 'Sort by' : 'Type of task') + '</h2></div><button class="xbtn" data-go="feed" aria-label="' + T('Close') + '">' + I.x + '</button></div><div class="opts">' + optList(kind, o, w, net) + '</div></div></div>';
}
function feedCard(u, o, w, net, sc_, row, half) {
  const name = net ? w.name(net) : T('All networks'), lockedNet = net && w.isLocked(net), rows = sc_.rows;
  const cur = net && !lockedNet ? accCur(net) : null, multi = !!net && !lockedNet && axMulti(net), ask = multi && !cur, notes = axNotes(net, w);
  const lead = net ? plate(net, 'md', lockedNet) : ico(I.layers, '#14b8a6', '#0ea5e9');
  const head = (sub) => '<div class="card-h' + (multi && cur ? ' ax-h' : '') + '">' + lead + '<div><h2>' + name + '</h2><p>' + sub + '</p></div>' + (multi && cur ? axPill(net, w) : '') + '</div>'
    + (multi && cur && isWide() ? axPop(net, w) : '');
  const wrap = (inner) => '<section class="card s-feed' + (half ? ' half' : '') + '">' + inner + '</section>';
  const tiles = (list, lk, tag) => '<div class="ns-g">' + list.map((x) => '<' + (tag || 'button') + ' class="nt" data-net="' + x[0] + '">' + plate(x[0], '', lk) + tileName(SHORT[x[0]] || x[1]) + '<small>' + n(x[2]) + '</small></' + (tag || 'button') + '>').join('') + '</div>';
  const link = '<a class="btn-p" href="' + href('profile', 'do=add' + (net ? '&net=' + net : '')) + '">' + T('Link account') + ' ' + I.arrow + '</a>';
  if (o.feed === 'nolinks') return '<section class="card s-feed full"><div class="empty">' + ico(I.link, '#3b82f6', '#6366f1') + '<h3>' + T('Link a social account') + '</h3><p>' + T('Tasks are done from your own social accounts. Link one in your profile and its tasks open here.') + '</p>'
    + tiles(w.locked.slice(0, 6), 0, 'span') + '<div class="row">' + link + '</div></div></section>';
  if (lockedNet) {
    const shut = axShut(net, w), gone = STATE.axn && STATE.axn.k === 'goneLast' && STATE.axn.net === net ? '<b>' + axS('goneLast', 0, { was: axName(net, STATE.axn.was) }) + '.</b> ' : '';
    return wrap(head(shut ? T(AX_ST[axSorted(net)[0][2]][0]) : T('Not linked yet')) + (shut || '<div class="empty">' + plate(net, '', 1) + '<h3>' + TF('Link {net}', { net: name }) + '</h3><p>' + gone
      + plF(w.count(net), '{n} task is waiting. It is done from your own {net} account, so link one in your profile first.', '{n} tasks are waiting. They are done from your own {net} account, so link one in your profile first.', { n: '<b class="n">' + n(w.count(net)) + '</b>', net: name })
      + '</p><div class="row">' + link + '</div></div>')); }
  if (o.feed === 'error') return wrap(head(T('Tasks did not load')) + '<div class="empty">' + ico(I.refresh, '#f43f5e', '#be123c') + '<h3>' + T('Could not load tasks') + '</h3><p>' + T('Check your connection and try again.') + '</p><div class="row"><button class="btn" data-go="feed">' + I.refresh + T('Try again') + '</button></div></div>');
  if (o.feed === 'loading' || STATE.axl) return wrap(head(T('Loading tasks…')) + '<div class="rows">' + [0, 1, 2, 3, 4, 5].map(() => '<div class="sk-row"><i class="sk"></i><div><b class="sk"></b><small class="sk"></small></div><em class="sk"></em></div>').join('') + '</div>');
  if (ask) return wrap(head(accsOk(net).length + gap() + pl(accsOk(net).length, 'account', 'accounts')) + notes + axAsk(net, w));
  if (!sc_.total && cur && multi) { const others = axOthers(net, w); if (others.length) return wrap(head(T('No tasks right now')) + notes + axDry(net, w, others)); }
  if (!sc_.total && net && netPausedOf(w, net).length) { const p = netPausedOf(w, net)[0];
    return wrap(head(T('No tasks right now')) + notes + '<div class="empty">' + plate(net, '', 1) + '<h3>' + TF('No tasks on {net} right now', { net: name }) + '</h3><p>' + TF('{net} tasks are paused until {date}: the follows sent from your account were not made.', { net: name, date: '<b>' + DT.dayT(p.until) + '</b>' }) + '</p><p>' + TF('{net} does not show the follows made from your account. Usually this means that {net} has limited your account. Open any profile on {net} and check that your follow stays. Other networks work as usual.', { net: name }) + '</p></div>'); }
  if (!sc_.total) {
    const mine = w.linked.filter((x) => x[0] !== net && x[2]).slice(0, 3), other = w.locked.filter((x) => x[2]).slice(0, 3), brk = pausedIn(w, net);
    const next = (mine.length ? T('New tasks appear through the day. Your other networks have tasks:') + '</p>' + tiles(mine, 0) : other.length ? T('New tasks appear through the day. Other networks have tasks. Link an account to open them:') + '</p>' + tiles(other, 1) : T('New tasks appear through the day. Check back a little later.') + '</p>') + surfWay(u);
    if (brk.length) return wrap(head(T('No tasks right now')) + notes + netPauseStrip(w) + '<div class="empty pz-e">' + ico(I.clock, '#f59e0b', '#f97316') + '<h3>' + pzTitle() + '</h3><p>' + pzWhy() + '</p>' + pzRows(w, brk, PZ_SHOW) + '<p class="pz-next">' + next + '</div>');
    return wrap(head(T('No tasks right now')) + notes + netPauseStrip(w) + '<div class="empty">' + ico(I.tasks, '#14b8a6', '#0ea5e9') + '<h3>' + (net ? TF('No tasks on {net} right now', { net: name }) : T('No tasks right now')) + '</h3><p>' + next + '</div>');
  }
  if (STATE.action === 'hp' && !sc_.shown) return wrap(head(T('Higher pay')) + notes + hpStrip(w, net, sc_) + '<div class="empty">' + ico(I.star, '#f59e0b', '#f97316') + '<h3>' + T('No higher-paid tasks right now') + '</h3><p>'
    + T('They appear when customers place them: level A sees them first, level B 30 minutes later.') + '</p><div class="row"><button class="btn-p" data-act="all">' + T('Show all tasks') + '</button></div></div>');
  const oneType = Object.keys(sc_.types).length < 2, wide = isWide();
  const pop = (kind) => { if (!(wide && o.menu === kind)) return ''; const list = optList(kind, o, w, net);
    return '<div class="pop' + (kind === 'sort' ? ' end' : '') + ((list.match(/class="opt/g) || []).length > 10 ? ' many' : '') + '">' + list + '</div>'; };
  return wrap(head(net ? '<span class="n">' + n(sc_.total) + '</span>' + gap() + pl(sc_.total, 'task', 'tasks') + (cur && !multi ? ' · ' + axName(net, cur[1]) : '') : TF('{tasks} {inNetworks}', { tasks: '<span class="n">' + n(sc_.total) + '</span>' + gap() + pl(sc_.total, 'task', 'tasks'), inNetworks: plF(w.linked.length, 'in {n} network', 'in {n} networks', { n: w.linked.length }) }))
    + '<div class="tb" data-coach="tb"><button class="dd' + (STATE.action !== 'all' ? ' set' : '') + '" data-go="types"' + (oneType ? ' disabled' : '') + '><span>' + T('Type') + '</span><b>' + (STATE.action !== 'all' ? T(kindOf(STATE.action)[0]) : oneType ? T(kindOf(Object.keys(sc_.types)[0])[0]) : T('All~kinds')) + '</b>' + (oneType ? '' : I.down) + '</button>'
    + '<button class="dd' + (STATE.sort === 'new' ? ' set' : '') + '" data-go="sorts"><span>' + T('Sort') + '</span><b>' + T(STATE.sort === 'new' ? 'Newest' : 'Top reward') + '</b>' + I.down + '</button>' + pop('types') + pop('sort') + '</div>'
    + notes
    + netPauseStrip(w)
    + breakStrip(w, net)
    + hpStrip(w, net, sc_)
    + (!wide && w.linked.length === 1 && w.locked.length ? '<div class="feed-notes"><div class="strip">' + I.lock + '<span><b>' + plF(w.locked.length, '{n} more network', '{n} more networks', { n: w.locked.length }) + '</b> · <span class="n">' + n(w.lockedTotal) + '</span>' + gap() + pl(w.lockedTotal, 'task', 'tasks') + '</span><button class="lnk" data-go="nets">' + T('Link account') + ' ' + I.chev + '</button></div></div>' : '')
    + '<div class="rows' + (sc_.shown > PER ? ' full' : '') + '">' + rows.map((r, i) => '<button class="trow' + (half && row && r.id === row.id ? ' sel" aria-current="true' : '') + '" data-row="' + r.id + '"' + (i === 0 ? ' data-coach="row"' : '') + '><span class="rp">' + plate(r.net, 'md') + '<i class="ab">' + kindOf(r.action, r.net)[1] + '</i></span>'
      + '<span class="tr-m"><b>' + labelOf(r, w) + '</b>' + metaLine(r.target, TF('{n} left', { n: cntN(r.left) })) + '</span><span class="tr-r">' + money(r.reward) + (r.level ? '<em class="tr-hp">' + T('Higher pay') + '</em>' : '') + '</span></button>').join('')
      + (sc_.shown > PER && rows.length < PER ? '<div class="rows-end">' + T('This is the end of the list.') + '</div>' : '') + '</div>'
    + (sc_.shown <= PER ? '<div class="list-end">' + T('That is all for now. New tasks appear through the day.') + '</div>' : '') + pagerOf({ page: sc_.page, pages: sc_.pages, total: sc_.shown, rows: rows.length }));
}
function restricted() {
  return '<section class="card s-feed full"><div class="empty">' + ico(I.shield, '#f59e0b', '#f97316') + '<h3>' + T('Your account is restricted') + '</h3>'
    + '<p>' + T('Tasks, Premium, payouts and linking accounts are paused for now. Your balance stays as it is.') + '</p>'
    + '<div class="row"><a class="btn-p" href="' + href('support', 'scene=s-restricted') + '">' + T('Appeal the restriction') + ' ' + I.arrow + '</a></div>'
    + '<div class="row"><a class="btn" href="' + href('profile', 'scene=rest') + '">' + T('My warnings') + '</a></div>'
    + '<p class="rst-x">' + T('If you think it is a mistake, say why in the appeal. A person reads every appeal.') + '</p></div></section>';
}
function sitePaused() {
  return '<section class="card s-feed full"><div class="empty">' + ico(I.clock, '#64748b', '#475569') + '<h3>' + T('Tasks are paused for a short time') + '</h3>'
    + '<p>' + T('New tasks are not given out right now. The tasks you sent are checked as usual, and your balance stays as it is.') + '</p>'
    + '<div class="row"><a class="btn-p" href="' + href('my-tasks') + '">' + T('Open My tasks') + '</a></div></div></section>';
}
const PAGE = {
  id: 'tasks', title: 'Tasks', short: 'Tasks~short',
  state: (q) => Object.assign({ scene: '', net: q.get('net') || '', action: 'all', sort: 'reward', sel: '', page: Number(q.get('p')) || 1, done: {} }, PAGE.sceneState ? PAGE.sceneState(q) : null),
  topRight: (u) => { const d = PAGE.view(u).w.today; return d ? '<a class="today" href="' + href('my-tasks') + '" data-coach="today"><span class="tl">' + T('Today') + '</span><b>' + money(d.sum) + '</b><span class="only-pc">· ' + n(d.tasks) + gap() + pl(d.tasks, 'task', 'tasks') + '</span></a>' : ''; },
  view(u) {
    const o = sc(u), w = feedWorld(u, o);
    if (!w.linked.length && o.feed === 'list') o.feed = 'nolinks';
    const net = curNet(o, w), s2 = feedScope(o, w, net), row = (o.task && STATE.tkeep) || curRow(s2, o), wide = isWide();
    if (s2.state && o.feed === 'list') o.feed = s2.state;
    const list = o.feed !== 'nolinks' && !(net && w.isLocked(net)) && !['error', 'loading'].includes(o.feed) && s2.total > 0 && !STATE.axl && !(net && axMulti(net) && !accCur(net));
    return { o, w, net, s2, row, wide, panel: wide && list && !!row };
  },
  render(u) {
    const v = PAGE.view(u), o = v.o;
    if (o.feed === 'restricted') return restricted();
    if (o.feed === 'paused') return sitePaused();
    return (v.w.active ? actBar(v.w.active) : '') + (o.feed === 'nolinks' ? '' : v.wide ? netList(u, v.w, v.net) : scopeBar(v.w, v.net)) + feedCard(u, o, v.w, v.net, v.s2, v.row, v.panel)
      + (v.panel ? '<aside class="card s-task">' + taskView(u, o.task ? o : Object.assign({}, o, { task: 'new' }), v.w, v.row, false) + '</aside>' : '');
  },
  overlay(u) {
    const v = PAGE.view(u), o = v.o;
    if (o.feed === 'restricted' || o.feed === 'paused') return '';
    let h = '';
    if (!v.wide && o.menu === 'nets') h += netsSheet(u, v.w, v.net);
    if (!v.wide && (o.menu === 'types' || o.menu === 'sort')) h += menuSheet(o.menu, o, v.w, v.net);
    if (o.sheet === 'hp') h += hpSheet(v.w, v.s2);
    if (STATE.ax && (!v.wide || v.net !== STATE.ax.net)) h += axSheet(v.w);
    if (o.task && v.row && !v.wide) h += '<div class="ov" data-go="feed"><div class="ov-box" role="dialog" aria-modal="true" aria-label="' + T('Task') + '" tabindex="-1">' + taskView(u, o, v.w, v.row, true) + '</div></div>';
    if (o.task === 'report') h += reportBox();
    return h;
  },
  mark: () => isWide() + '|' + (window.innerWidth < 520),
  resize() { if (PAGE.w !== PAGE.mark()) render(); },
  after() {
    PAGE.w = PAGE.mark();
    const open = !!document.querySelector('.ov');
    if (open && !PAGE.pushed) { history.pushState({ ov: 1 }, ''); PAGE.pushed = true; }
    else if (!open && PAGE.pushed) { PAGE.pushed = false; history.back(); }
    if (open && !PAGE.wasOpen) { const box = document.querySelector('.ov:last-of-type .ov-box'); if (box) box.focus({ preventScroll: true }); }
    PAGE.wasOpen = open;
    document.documentElement.classList.toggle('dragfile', PAGE.dragScene() || PAGE.drag > 0);
    feedLoad();
  },
  drag: 0, dragScene: () => STATE.scene === 'task-drag',
  dropped(f) { const v = PAGE.view(ME()); if (v.row) STATE.sel = v.row.id; PAGE.drag = 0; STATE.done.copy = 1; STATE.done.open = 1; STATE.scene = fileScene(f); render(); },
  turn(p) {
    STATE.page = p; STATE.sel = ''; STATE.done = {}; STATE.tkeep = null;
    if (STATE.scene && !/^feed/.test(STATE.scene)) STATE.scene = 'feed';
    render();
    const card = document.querySelector('.s-feed'); if (card && card.getBoundingClientRect().top < 0) card.scrollIntoView({ block: 'start' });
  },
  closeTop() {
    const o = sc(ME());
    if (STATE.more) { STATE.more = false; render(); return true; }
    if (STATE.ax) { STATE.ax = null; AX.back = true; render(); return true; }
    if (o.task === 'accs' || o.task === 'pick') { AX.cell = true; STATE.scene = 'task-new'; render(); return true; }
    if (o.task === 'move') { if (STATE.axm && STATE.axm.busy) return true; STATE.axm = null; AX.cell = true; STATE.scene = AX.ret || 'task-run'; render(); return true; }
    if (o.task === 'report') { STATE.scene = 'task-run'; render(); return true; }
    if (o.menu || (o.task && !isWide())) { STATE.scene = 'feed'; render(); return true; }
    return false;
  },
  keys(e) {
    if (e.key === 'Escape') { if (PAGE.closeTop()) e.preventDefault(); return; }
    if (!isWide() || /^(INPUT|SELECT|TEXTAREA)$/.test((e.target.tagName || ''))) return;
    const v = PAGE.view(ME()), s2 = v.s2;
    const show = () => { STATE.done = {}; STATE.scene = 'task-new'; render(); const el = document.querySelector('.trow.sel'); if (el) el.scrollIntoView({ block: 'nearest' }); };
    if ((e.key === 'ArrowDown' || e.key === 'ArrowUp') && v.panel) { if (stepRow(s2, v.row, e.key === 'ArrowDown' ? 1 : -1)) show(); e.preventDefault(); }
    else if (['ArrowRight', 'ArrowLeft', 'PageDown', 'PageUp'].includes(e.key) && s2.pages > 1 && !e.target.closest('.pop')) {
      const p = s2.page + (e.key === 'ArrowRight' || e.key === 'PageDown' ? 1 : -1);
      if (p >= 1 && p <= s2.pages) { PAGE.turn(p); } e.preventDefault();
    } else if (e.key === 'Enter' && !e.target.closest('button, a')) { const b = document.querySelector('.s-task .btn-p:not([disabled])'); if (b) { b.click(); e.preventDefault(); } }
  },
  reset() { STATE.scene = ''; STATE.net = ''; STATE.sel = ''; STATE.page = 1; STATE.action = 'all'; STATE.sort = 'reward'; STATE.done = {}; if (PAGE.sceneReset) PAGE.sceneReset(''); },
  onSel() { STATE.net = ''; STATE.sel = ''; STATE.page = 1; STATE.action = 'all'; STATE.sort = 'reward'; STATE.done = {}; if (PAGE.sceneReset) PAGE.sceneReset(STATE.scene); },
  tips: () => [['scope', 'Every network at once', 'The list shows all tasks you can take, best paid first. Pick a network to see only its tasks. The places stay the same from day to day.'],
    ['tb', 'Narrow the list', 'Choose one type of task, or put the newest first.'],
    ['row', 'Choose a task', 'The amount on the right is what you get after the check. “Left” is how many people can still take it.'],
    ['acc', 'Your accounts', 'Tasks start from the account shown here. Tap it to switch: each of your accounts has its own tasks.'],
    ['today', 'Your day', 'What you have earned today. Open it to see every task and its status.']],
  click(e) {
    let g = e.target.closest('[data-go]');
    if (g && g.classList.contains('ov') && e.target.closest('.ov-box')) g = null;
    const u = ME(), v = PAGE.view(u), o = v.o;
    const set = (scene) => { if (v.row && /^task-|^api-|^acc-task/.test(scene)) STATE.sel = v.row.id; STATE.scene = scene; render(); };
    const drop = () => { STATE.tkeep = null; STATE.tacc = null; STATE.axm = null; };
    if (o.menu && v.wide && !e.target.closest('.pop') && !e.target.closest('.dd')) { set('feed'); return true; }
    const nt = e.target.closest('[data-net]');
    if (nt) { STATE.net = nt.dataset.net === STATE.net && nt.classList.contains('sl') ? '' : nt.dataset.net; STATE.action = 'all'; STATE.sel = ''; STATE.page = 1; set(STATE.net && v.w.isLocked(STATE.net) ? 'feed-link' : 'feed'); return true; }
    const ac = e.target.closest('[data-act]');
    if (ac) { STATE.action = ac.dataset.act; STATE.sel = ''; STATE.page = 1; set('feed'); return true; }
    const so = e.target.closest('[data-sort]');
    if (so) { STATE.sort = so.dataset.sort; STATE.sel = ''; STATE.page = 1; set('feed'); return true; }
    const pg = e.target.closest('[data-page]');
    if (pg) { if (!pg.disabled) PAGE.turn(Number(pg.dataset.page)); return true; }
    const lk = e.target.closest('[data-lock]');
    if (lk) { drop(); STATE.hpLock = lk.dataset.lock; STATE.hpNet = ''; STATE.scene = 'hp-lock'; render(); return true; }
    const rw = e.target.closest('[data-row]');
    if (rw) { drop(); STATE.sel = rw.dataset.row; STATE.done = {}; STATE.scene = 'task-new'; render(); return true; }
    if (!g) return false;
    const go = g.dataset.go, row = v.row;
    if (!/^https?:/.test(g.getAttribute('href') || '')) e.preventDefault();
    if (g.disabled) return true;
    if (PAGE.mockGo && PAGE.mockGo(go)) {  }
    else if (go === 'feed') { drop(); if (PAGE.feedAgain) PAGE.feedAgain(); set('feed'); }
    else if (go === 'nets') set(v.wide ? 'feed' : 'feed-nets');
    else if (go === 'hp-strip') { STATE.hpOpen = !STATE.hpOpen; render(); }
    else if (go === 'pz-all') { STATE.pzAll = true; render(); }
    else if (go === 'hp-filter') { drop(); STATE.action = 'hp'; STATE.page = 1; set('feed'); }
    else if (go === 'hp-lock') { drop(); STATE.hpLock = ''; STATE.hpNet = g.dataset.net || ''; STATE.scene = 'hp-lock'; render(); }
    else if (go === 'hp-hide') { const on = !(v.w.hp && v.w.hp.hide); STATE.hpOpen = false; set('feed'); act('hpHide', { on }); }
    else if (go === 'types') set(o.menu === 'types' ? 'feed' : 'feed-types');
    else if (go === 'sorts') set(o.menu === 'sort' ? 'feed' : 'feed-sort');
    else if (taskGo(go, PAGE.work(v, set, row), g, row)) {  }
    else if (go === 'next') { drop();
      const given = typeof FEED !== 'undefined' && FEED.next ? FEED.next : null;
      if (given) { FEED.next = null; STATE.tkeep = given; STATE.sel = given.id; }
      else if (!stepRow(v.s2, row, 1)) { STATE.sel = ''; STATE.page = 1; }
      STATE.done = {}; STATE.scene = 'task-new'; render(); }
    else if (go === 'mytasks') location.href = href('my-tasks');
    else if (go === 'profile') location.href = href('profile', 'do=add' + (row ? '&net=' + row.net : ''));
    return true;
  },
};
const FEED = { networks: [], hourly: [], hourlyAt: 0, netPaused: [], used: [], today: null, active: null,
  behind: null,
  gone: [] };
const pauseEnd = (p) => FEED.hourlyAt + p.retry_min * 60000;
function pauseOver() {
  if (!FEED.hourly.length || FEED.overAt === FEED.hourlyAt || !FEED.hourly.some((p) => pauseEnd(p) <= DT.now())) return;
  FEED.overAt = FEED.hourlyAt; setTimeout(() => refresh(true), 1500 + Math.random() * 2500);
}
const FL = { key: '', list: null, seed: null, want: null, asking: '', failed: '' };
const noScheme = (u) => String(u || '').replace(/^https?:\/\//i, '').replace(/\/+$/, '');
const pick = (net) => ({ net: net || '', action: STATE.action && STATE.action !== 'all' ? STATE.action : '', sort: STATE.sort === 'new' ? 'new' : 'reward', page: Math.max(1, STATE.page || 1) });
const keyOf = (c) => [c.net, c.action, c.sort, c.page].join('|');
const listUrl = (c) => '/api/cabinet/tasks/list?sort=' + c.sort + '&p=' + c.page + (c.net ? '&net=' + encodeURIComponent(c.net) : '') + (c.action ? '&action=' + encodeURIComponent(c.action) : '');
const rowOf = (r) => ({ id: String(r.id), order: r.id, net: r.platform, action: r.action, label: r.label, reward: r.reward, target: r.target || '', left: r.left, level: r.level || null });
const lockOf = (r) => ({ id: 'lk' + r.id, order: r.id, net: r.platform, action: r.action, label: r.label, reward: r.reward, target: '', left: r.left, level: r.level, at: Date.parse(r.at), locked: true });
const heldOf = (a) => ({ id: String(a.order_id), order: a.order_id, net: a.platform, action: a.action, label: a.label, reward: a.reward, target: isHandle(a.target) ? a.target : '', url: noScheme(a.target_url),
  left: null, when: Date.parse(a.at), comment: a.comment || '', sendAt: a.send_after ? Date.parse(a.send_after) : 0, until: a.held_until ? Date.parse(a.held_until) : 0, tries: a.attempts || 0, acc: a.account || '',
  checking: !!a.checking, site: !!a.site_check });
const heldScene = (a) => (a.checking ? 'api-rechecking' : a.site_check ? 'task-api' : 'task-shot');
function took(list) {
  if (STATE) { if (!list.action && STATE.action !== 'all') STATE.action = 'all'; STATE.page = list.page; }
  FL.list = list; FL.key = keyOf({ net: list.net, action: list.action, sort: list.sort, page: list.page }); FL.failed = ''; FL.want = null;
  FEED.gone = [];
}
function behindCheck() {
  if (FEED.behind == null || (STATE.tkeep && String(STATE.tkeep.order) === String(FEED.behind))) return;
  FEED.behind = null; setTimeout(() => refresh(true), 0);
}
function leftList(row) {
  const L = FL.list, id = String(row.id);
  if (!L || !L.rows.some((r) => String(r.id) === id)) return;
  const less = (o, k) => { if (o && o[k] > 0) o[k] -= 1; };
  L.rows = L.rows.filter((r) => String(r.id) !== id);
  less(L, 'total'); less(L, 'shown'); less(L.types, kindKey(row.action, row.net));
  if (row.level) { less(L, 'hp'); less(FEED.hp && FEED.hp.open_by_net, row.net); }
  L.pages = Math.max(1, Math.ceil(L.shown / L.per));
  const net = FEED.networks.find((x) => x.platform === row.net); if (net) less(net, 'count');
  if (!L.rows.length && L.shown > 0) listAgain();
}
function listAgain(next) {
  const L = FL.list;
  if (!L) { refresh(true); return; }
  const c = { net: L.net, action: L.action, sort: L.sort, page: L.page }, key = keyOf(c);
  ask('GET', listUrl(c) + (next ? '&next=1' : '')).then((r) => {
    if (!r.ok) return;
    const d = r.data;
    if (d.state !== 'ok') { LIVE.page = Object.assign({}, LIVE.page, { state: d.state }); render(); return; }
    FEED.networks = d.networks; FEED.hourly = d.hourly; FEED.hourlyAt = DT.now(); FEED.netPaused = d.net_paused || []; SITE_KINDS = d.site_kinds || {};
    if (d.hp) FEED.hp = d.hp;
    if (d.levels) FEED.levels = d.levels;
    if (d.balance != null && LIVE.me && LIVE.frame && LIVE.frame.user) { LIVE.frame.user.balance = d.balance; LIVE.me.balance = d.balance; }
    if (FL.key === key && !FL.want) took(d.list);
    FEED.next = next && d.next ? rowOf(d.next) : null;
    render();
  });
}
function feedWorld(u, o) {
  const d = LIVE.page || {};
  if (d.state === 'restricted' || d.state === 'paused') o.feed = d.state;
  const used = FEED.used, at = (k) => { const i = used.indexOf(k); return i < 0 ? 1e6 : i; };
  const row = (x) => [x.platform, netLabel(x.platform), x.count];
  const linked = FEED.networks.filter((x) => x.linked).map(row).sort((a, b) => at(a[0]) - at(b[0]) || b[2] - a[2]);
  const locked = FEED.networks.filter((x) => !x.linked && x.count > 0).map(row).sort((a, b) => b[2] - a[2]);
  const all = linked.concat(locked), find = (k) => all.find((x) => x[0] === k), isLinked = (k) => linked.some((x) => x[0] === k);
  if (STATE.net && !find(STATE.net)) STATE.net = '';
  const a = FEED.active, inHand = STATE.tkeep && a && String(a.order_id) === String(STATE.tkeep.order) && !!o.task;
  pauseOver(); behindCheck();
  const w = { all, linked, locked, mult: 1, name: (k) => (find(k) || [k, netLabel(k)])[1], count: (k) => (find(k) || [k, k, 0])[2], isLocked: (k) => !isLinked(k),
    openFor: (k) => (find(k) || [k, k, 0])[2],
    total: linked.reduce((s, x) => s + x[2], 0), lockedTotal: locked.reduce((s, x) => s + x[2], 0),
    paused: FEED.hourly.map((p) => ({ net: p.platform, action: p.action, until: pauseEnd(p), limit: p.limit, day: !!p.day })).filter((p) => p.until > DT.now()),
    netPaused: FEED.netPaused.map((p) => ({ net: p.platform, until: Date.parse(p.until) })),
    active: a && !inHand ? (a.premium ? { net: a.platform, action: a.action, label: T(a.label), target: '', when: DT.now(), premium: true } : heldOf(a)) : null,
    today: FEED.today && (FEED.today.sum > 0 || FEED.today.tasks > 0) ? FEED.today : null,
    hp: FEED.hp ? { open: FEED.hp.open_by_net || {}, top: FEED.hp.open_top || 0, locked: FEED.hp.locked_by_net || {}, levels: FEED.levels || {}, hide: !!FEED.hide } : null };
  w.open = () => w.total;
  return w;
}
function feedScope(o, w, net) {
  const none = (state) => ({ rows: [], ids: [], row: () => null, types: {}, hp: 0, total: 0, shown: 0, page: 1, pages: 1, base: 0, state, locked: [], lock: () => null });
  if ((LIVE.page || {}).state !== 'ok' || (net && w.isLocked(net)) || !w.linked.length) return none('');
  const c = pick(net), key = keyOf(c);
  if (FL.seed) {
    const s = FL.seed, one = !s.net && w.linked.length === 1 && c.net === w.linked[0][0]; FL.seed = null;
    if ((s.net === c.net || one) && s.sort === c.sort) took(one ? Object.assign({}, s, { net: c.net }) : s);
  }
  if (FL.key !== keyOf(pick(net))) { const k2 = keyOf(pick(net)); FL.want = { key: k2, c: pick(net) }; return none(FL.failed === k2 ? 'error' : 'loading'); }
  const L = FL.list, rows = L.rows.map(rowOf).filter((r) => !FEED.gone.includes(r.id) || (r.id === STATE.sel && STATE.scene === 'e-taken'));
  const locked = (L.locked_rows || []).map(lockOf);
  return { rows, ids: rows.map((r) => r.id), row: (id) => rows.find((r) => r.id === id) || null, types: L.types, hp: L.hp || 0, total: L.total, shown: L.shown, page: L.page, pages: L.pages, base: (L.page - 1) * L.per, state: '', locked, lock: (id) => locked.find((r) => r.id === id) || null };
}
function feedLoad() {
  const want = FL.want;
  if (!want || LIVE.failed || FL.asking === want.key || FL.failed === want.key) return;
  FL.asking = want.key;
  ask('GET', listUrl(want.c)).then((r) => {
    FL.asking = '';
    if (r.code === 'NO_SESSION') return;
    if (!r.ok) { FL.failed = want.key; render(); return; }
    if (r.data.state !== 'ok') { LIVE.page = Object.assign({}, LIVE.page, { state: r.data.state }); render(); return; }
    FEED.networks = r.data.networks; FEED.hourly = r.data.hourly; FEED.hourlyAt = DT.now(); FEED.netPaused = r.data.net_paused || []; SITE_KINDS = r.data.site_kinds || {};
    if (FL.want && FL.want.key === want.key) took(r.data.list);
    render();
  });
}
PAGE.live = {
  path() {
    const q = HOST.query(), c = STATE && STATE.theme ? pick(STATE.net) : { net: q.get('net') || '', action: '', sort: 'reward', page: Number(q.get('p')) || 1 };
    return '/api/cabinet/tasks?lang=' + LIVE.lang + '&sort=' + c.sort + '&p=' + c.page + (c.net ? '&net=' + encodeURIComponent(c.net) : '') + (c.action ? '&action=' + encodeURIComponent(c.action) : '');
  },
  fill(f, d) {
    if (d.state !== 'ok') { FEED.networks = []; FEED.hourly = []; FEED.netPaused = []; FEED.active = null; FEED.today = null; FEED.hp = null; FEED.levels = {}; FEED.hide = false; FL.list = null; FL.key = ''; FL.seed = null; return {}; }
    FEED.networks = d.networks; FEED.hourly = d.hourly; FEED.hourlyAt = DT.now(); FEED.netPaused = d.net_paused || []; SITE_KINDS = d.site_kinds || {}; FEED.used = d.used; FEED.today = d.today; FEED.active = d.active;
    FEED.hp = d.hp || { open_by_net: {}, open_top: 0, locked_by_net: {} }; FEED.levels = d.levels || {}; FEED.hide = !!(d.prefs && d.prefs.hide_locked);
    PREMIUM = Object.assign({}, PREMIUM, { open: d.premium.open, top: d.premium.top, paused: d.premium.paused ? Date.parse(d.premium.paused.until) : 0 });
    TASK_TRIES = d.attempts_max; ACC_LIMIT = d.account_limits; TASK_GAP = Number(d.cooldown_sec) || 0;
    FEED.behind = null;
    const open = Object.fromEntries(d.networks.map((x) => [x.platform, x.count]));
    LIVE.accounts = d.accounts.map((a) => [a.platform, a.username, a.state, open[a.platform] || 0, a.current ? 1 : 0, { id: a.id }]);
    FL.seed = d.list; FL.failed = '';
    return {};
  },
  fresh: 120000,
  acts: {
    hpHide: async ({ on }) => { FEED.hide = !!on; const r = await ask('POST', '/api/cabinet/prefs', { key: 'tasks.hide_locked', value: on ? '1' : '' }); if (!r.ok) FEED.hide = !on; await refresh(true); return r; },
  },
};
PAGE.frame = (u) => ((LIVE.page || {}).state === 'ok' ? { tasksOpen: PAGE.view(u).w.total } : null);
PAGE.feedAgain = () => { FL.failed = ''; };
PAGE.work = (v, set, row) => {
  const clocks = (d) => ({ comment: (d.completion && d.completion.assigned_comment) || '', until: d.expires_in_sec ? DT.now() + d.expires_in_sec * 1000 : 0, sendAt: DT.now() + (d.submit_after_sec || 0) * 1000, when: DT.now() });
  const hold = (a) => { STATE.tkeep = heldOf(a); STATE.sel = STATE.tkeep.id; STATE.done = {}; set(heldScene(a)); };
  return Object.assign(workBase(v, set, row), {
    started: (d, acc) => {
      const g = d.instead_of && d.given ? d.given : null;
      const mine = g ? Object.assign({}, row, { id: String(g.id), order: g.id, label: g.label || row.label, reward: g.reward, target: g.target || '', level: g.level || null }) : row;
      if (g) { if (!FEED.gone.includes(String(row.id))) FEED.gone.push(String(row.id)); leftList(row); STATE.sel = mine.id; }
      STATE.tkeep = Object.assign({}, mine, clocks(d), { url: noScheme((d.task || {}).target_url), left: null });
      STATE.tacc = acc ? { id: mine.id, net: mine.net, name: acc } : null;
      FEED.behind = mine.order;
      leftList(mine);
      set(d.api_check_enabled ? 'task-api' : 'task-run');
    },
    gone: (row) => { if (!FEED.gone.includes(String(row.id))) FEED.gone.push(String(row.id)); },
    moved: (d) => { if (STATE.tkeep) STATE.tkeep = Object.assign({}, STATE.tkeep, clocks(d)); },
    resume: (act) => { const a = FEED.active || act;
      if (a && a.premium) { location.href = href('premium'); return; }
      if (a && a.status) { hold(a); return; }
      refresh(true).then(() => { const b = FEED.active; if (b && b.premium) location.href = href('premium'); else if (b) hold(b); else { STATE.tkeep = null; set('feed'); } }); },
    busyName: (act) => { const a = act || FEED.active; return a ? (a.premium ? T(a.label) : labelOf({ action: a.action, net: a.platform, label: a.label }, { name: netLabel })) : ''; },
    sync: () => { refresh(true); },
    end: (how) => { STATE.tacc = null; STATE.axm = null; FEED.behind = null;
      if (how === 'refresh') { refresh(true).then(() => { const a = FEED.active; if (a && !a.premium && STATE.tkeep && String(a.order_id) === String(STATE.tkeep.order)) hold(a); else { STATE.tkeep = null; set('feed'); } }); return; }
      FEED.active = null;
      if (how === 'cancelled' || how === 'dead') { STATE.tkeep = null; set('feed'); }
      else { STATE.scene = how === 'approved' ? 'task-approved' : 'task-review'; render(); }
      listAgain(how !== 'cancelled' && how !== 'dead'); },
  });
};
start();