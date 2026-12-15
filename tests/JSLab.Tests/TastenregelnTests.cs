using JSLab.Engine;
using Xunit;

namespace JSLab.Tests;

public class TastenregelnTests
{
    [Fact]
    public void StrgEnterImEditorFuehrtAus() => Assert.True(Tastenregeln.StrgEnterFuehrtAus(true, true, true));

    [Fact]
    public void StrgEnterOhneFokusInFremdemTextfeldFuehrtAus() => Assert.True(Tastenregeln.StrgEnterFuehrtAus(true, false, false));

    [Fact]
    public void StrgEnterInFremdemTextfeldBleibtDort() => Assert.False(Tastenregeln.StrgEnterFuehrtAus(true, false, true));

    [Fact]
    public void EnterMitWeiterenTastenFuehrtNichtAus() => Assert.False(Tastenregeln.StrgEnterFuehrtAus(false, true, false));
}
