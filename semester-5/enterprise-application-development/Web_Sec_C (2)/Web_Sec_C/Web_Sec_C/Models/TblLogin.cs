using System;
using System.Collections.Generic;

namespace Web_Sec_C.Models;

public partial class TblLogin
{
    public int PkUid { get; set; }

    public string? Username { get; set; }

    public string? Password { get; set; }

    public bool? CheckAdmin { get; set; }
}
