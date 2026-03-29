Page({
  data: {},

  onLoad() {},

  goToNaming() {
    wx.navigateTo({
      url: '/pages/naming/index',
    })
  },

  goToAltar() {
    wx.showToast({
      title: 'Altar is Loading...',
      icon: 'none',
      duration: 2000
    })
  }
})
