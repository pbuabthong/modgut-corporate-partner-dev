import $ from 'jquery'

export default function () {
  $(document).ready(() => {
    $('.close-sidebar-btn').click(function () {
      var classToSwitch = $(this).attr('data-class')
      var containerElement = '.app-container'
      $(containerElement).toggleClass(classToSwitch)

      var closeBtn = $(this)

      if (closeBtn.hasClass('is-active')) {
        closeBtn.removeClass('is-active')
        $('.app-version').addClass('xl:tw-pb-0')
        $('.app-version').show()
      } else {
        closeBtn.addClass('is-active')
        $('.app-version').removeClass('xl:tw-pb-0')
        $('.app-version').hide()
      }
    })
  })
}
