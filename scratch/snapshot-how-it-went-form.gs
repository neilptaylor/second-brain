// Builds the "How it went" Snapshot founding five form. Paste into script.google.com, run buildForm, check the log for the links.
function buildForm() {
  var f = FormApp.create('Your Snapshot: how it went');
  f.setDescription('Thank you for being one of my first five. Before we talk, fourteen quick questions, about ten minutes. Gut answers are best. Nothing here is a test, and "I didn\'t notice" is a genuinely useful answer.\n\nNeil');
  f.setCollectEmail(true);

  f.addTextItem().setTitle('Your name').setRequired(true);

  f.addPageBreakItem().setTitle('The experience');
  f.addMultipleChoiceItem().setTitle('Before we started recording, I told you about the Buddhist retreat and deep listening. How did that land?')
    .setChoiceValues(['It set the tone, I relaxed into it', 'Nice, but it didn\'t change much', 'I\'d have skipped it', 'I can\'t remember it']).setRequired(true);
  f.addMultipleChoiceItem().setTitle('I asked you to repeat my question back in your answer, so the final edit is only your voice. How did that feel at the time?')
    .setChoiceValues(['Natural after a few minutes', 'Odd, but worth it', 'It got in the way, I\'d prefer a normal back-and-forth']).setRequired(true);
  f.addMultipleChoiceItem().setTitle('Listening back, did hearing only your own voice work for you?')
    .setChoiceValues(['Yes, it felt like mine', 'I\'d have liked to hear the questions', 'I didn\'t notice either way', 'I haven\'t listened to it all yet']).setRequired(true);

  f.addPageBreakItem().setTitle('What you got');
  var items = ['My opening chat about deep listening', 'The 90-minute session, being properly listened to', 'The full hour of audio', 'The video clips', 'How polished the edit sounds'];
  f.addGridItem().setTitle('Rank these by how much they were worth to you. 1 is most valuable, 5 is least.')
    .setHelpText('Use each number once.')
    .setRows(items).setColumns(['1', '2', '3', '4', '5'])
    .setValidation(FormApp.createGridValidation().requireLimitOneResponsePerColumn().build())
    .setRequired(true);
  f.addMultipleChoiceItem().setTitle('Did the edit matter to you? A jump, a cut, a moment that sounded stitched together.')
    .setChoiceValues(['I didn\'t notice anything', 'I noticed, it didn\'t matter', 'I noticed, and it took the shine off', 'I\'d pay more for it to be seamless']).setRequired(true);
  f.addTextItem().setTitle('If you noticed something, where was it?');
  f.addParagraphTextItem().setTitle('What\'s the moment you were most glad you got down on tape? Why that one?').setRequired(true);

  f.addPageBreakItem().setTitle('Price and timing');
  f.addTextItem().setTitle('If a friend asked what it cost, what would you guess, without the founding discount? (£)').setRequired(true);
  f.addMultipleChoiceItem().setTitle('Say you were giving this to your partner or best friend as a present. Where does the price start to feel too much?')
    .setChoiceValues(['£149', '£199', '£249', '£299', '£349', '£399', 'More than that would still be fine']).setRequired(true);
  f.addMultipleChoiceItem().setTitle('How often would you do it again?')
    .setChoiceValues(['Once was enough', 'Once a year', 'Twice a year', 'Now and then, whenever something big happens (a new job, a move, a loss)']).setRequired(true);
  f.addMultipleChoiceItem().setTitle('If there was a bundle of three Snapshots to use within a year, split however you like between you and someone close to you, would you buy it?')
    .setChoiceValues(['Yes, today', 'Probably', 'Not for me']).setRequired(true);
  f.addTextItem().setTitle('Who would you give one to? First names are fine.');

  f.setConfirmationMessage('Thank you. See you on the call. Neil');
  Logger.log('Send this: ' + f.shortenFormUrl(f.getPublishedUrl()));
  Logger.log('Edit here: ' + f.getEditUrl());
}
