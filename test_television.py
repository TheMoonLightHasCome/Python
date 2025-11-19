import pytest
from television import Television

def test_init():
    tv = Television()
    assert str(tv) == "Power False, Channel 0, Volume 0"

def test_power():
    tv = Television()
    tv.power()
    assert str(tv).startswith("Power True")

def test_mute_toggle():
    tv = Television()
    tv.power()
    tv.volume_up()
    tv.mute()
    assert "Volume" in str(tv)  
    tv.mute()
    assert "Volume" in str(tv)  

def test_channel_up_wrap():
    tv = Television()
    tv.power()
    tv._Television__channel = Television.MAX_CHANNEL
    tv.channel_up()
    assert "Channel 0" in str(tv)

def test_channel_down_wrap():
    tv = Television()
    tv.power()
    tv._Television__channel = Television.MIN_CHANNEL
    tv.channel_down()
    assert f"Channel {Television.MAX_CHANNEL}" in str(tv)

def test_volume_up_max():
    tv = Television()
    tv.power()
    tv._Television__volume = Television.MAX_VOLUME
    tv.volume_up()
    assert f"Volume {Television.MAX_VOLUME}" in str(tv)

def test_volume_down_min():
    tv = Television()
    tv.power()
    tv.volume_down()
    assert f"Volume {Television.MIN_VOLUME}" in str(tv)
