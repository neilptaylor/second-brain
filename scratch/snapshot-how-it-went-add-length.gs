// Adds the "How long it ran" section to the live form, before "What you got". Run addLength once.
function addLength() {
  var f = FormApp.openById('1YpVsyfO4SWPDnqK3UXy76FwvJxloLOjwxLeYUfjKoN0');
  f.setDescription('Thank you for being one of my first five. Before we talk, fourteen quick questions, about ten minutes. Gut answers are best. Nothing here is a test, and "I didn\'t notice" is a genuinely useful answer.\n\nNeil');

  var target = f.getItems(FormApp.ItemType.PAGE_BREAK).filter(function (p) { return p.getTitle() === 'What you got'; })[0];
  var added = [];
  added.push(f.addPageBreakItem().setTitle('How long it ran'));
  added.push(f.addMultipleChoiceItem().setTitle('The session ran about 90 minutes. How did that feel at the time?')
    .setChoiceValues(['Too long, I was flagging by the end', 'About right', 'It flew by, I could have kept going']).setRequired(true));
  added.push(f.addMultipleChoiceItem().setTitle('The finished edit is just over an hour. Listening back, how did that length feel?')
    .setChoiceValues(['Too long, I drifted in places', 'About right', 'I wanted more', 'I haven\'t listened to it all yet']).setRequired(true));
  added.push(f.addMultipleChoiceItem().setTitle('Say the session were one hour instead. The deep listening intro and tech check would come as a short video you watch beforehand. Would we still get enough depth?')
    .setChoiceValues(['Yes, an hour would be plenty', 'Probably, but it might feel rushed', 'No, the best bits came late on']).setRequired(true));
  added.push(f.addMultipleChoiceItem().setTitle('The quick-fire round near the end: keep it or cut it?')
    .setChoiceValues(['Keep it, it was one of the best bits', 'Keep it, but make it shorter', 'Cut it, I\'d rather go deeper on fewer things', 'I can\'t remember it']).setRequired(true));

  var at = target.getIndex();
  added.forEach(function (item, i) { f.moveItem(item.getIndex(), at + i); });
  Logger.log('Done: ' + f.getItems().length + ' items');
}
